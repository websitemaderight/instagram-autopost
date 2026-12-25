"""Make Reel voiceovers with Google Cloud Text-to-Speech (Chirp 3 HD, Hindi India).

Reads request files in voiceovers/requests/*.json. Each file is a list of
{"id": "w2-reel1", "voice": "Zephyr", "text": "..."}. A request whose id
already has an mp3 in voiceovers/audio/ is skipped unless "redo": true.

To shape how a line is spoken, a request may give "markup" in place of "text"
(the same words with Google's pause tags: [pause short], [pause], [pause long])
or "ssml" (a <speak> document, for pauses of an exact length), and may add
"rate" (speaking pace: 1.0 is normal, 0.9 a little slower). Chirp 3 HD takes
no instruction about tone, so tone comes from the words and their punctuation.

"voice" is the short name of any Chirp 3 HD voice Google offers in Hindi
(India), such as "Kore" or "Charon"; pick the one that fits the Reel. Run
`python3 scripts/voiceover.py --list` to print the voices available now. Only
Chirp 3 HD voices are accepted, because the free monthly limit below is the
Chirp 3 HD one and other voice types are counted and priced separately.

Every call is logged in tts_usage.json (month, id, voice, characters, try #).
Free tier: 1,000,000 characters a month. Warns at 50% (opens a GitHub issue),
and stops making voiceovers at 90%.
Env: GOOGLE_TTS_API_KEY, GITHUB_TOKEN + GITHUB_REPOSITORY (for the warning issue).
"""
import base64, glob, json, os, sys, urllib.request
from datetime import datetime, timezone, timedelta

FREE = 1_000_000
WARN_AT, STOP_AT = 0.5, 0.9
LANG = "hi-IN"
MODEL = "Chirp3-HD"
PREFIX = f"{LANG}-{MODEL}-"
USAGE = "tts_usage.json"
OUT = "voiceovers/audio"
IST = timezone(timedelta(hours=5, minutes=30))


def load_usage():
    if os.path.exists(USAGE):
        return json.load(open(USAGE))
    return {"free_chars_per_month": FREE, "warn_at": WARN_AT, "stop_at": STOP_AT, "months": {}}


def save_usage(u):
    json.dump(u, open(USAGE, "w"), indent=2, ensure_ascii=False)
    open(USAGE, "a").write("\n")


def gh_issue(title, body):
    tok, repo = os.environ.get("GITHUB_TOKEN"), os.environ.get("GITHUB_REPOSITORY")
    if not (tok and repo):
        print("No GitHub token; warning not filed:", title)
        return
    req = urllib.request.Request(
        f"https://api.github.com/repos/{repo}/issues",
        data=json.dumps({"title": title, "body": body}).encode(),
        headers={"Authorization": f"Bearer {tok}", "Accept": "application/vnd.github+json"},
        method="POST")
    urllib.request.urlopen(req, timeout=30)


def list_voices(key):
    """Chirp 3 HD voices Google offers for LANG right now: {short name: gender}."""
    req = urllib.request.Request(
        f"https://texttospeech.googleapis.com/v1/voices?languageCode={LANG}",
        headers={"X-Goog-Api-Key": key})
    with urllib.request.urlopen(req, timeout=60) as r:
        voices = json.load(r).get("voices", [])
    return {v["name"][len(PREFIX):]: v.get("ssmlGender", "").lower()
            for v in voices if v.get("name", "").startswith(PREFIX)}


def short_name(voice):
    """'Kore' or 'hi-IN-Chirp3-HD-Kore' -> 'Kore'. None for any other voice type."""
    voice = (voice or "").strip()
    if voice.startswith(PREFIX):
        voice = voice[len(PREFIX):]
    return voice if voice.isalpha() else None


INPUT_KINDS = ("text", "markup", "ssml")


def spoken_input(r):
    """The one kind of input a request gives, and its words: ('markup', '...')."""
    kinds = [k for k in INPUT_KINDS if (r.get(k) or "").strip()]
    if len(kinds) != 1:
        raise ValueError(f"give exactly one of {', '.join(INPUT_KINDS)}")
    return kinds[0], r[kinds[0]].strip()


def synth(kind, words, voice, key, rate=None):
    body = {
        "input": {kind: words},
        "voice": {"languageCode": LANG, "name": PREFIX + voice},
        "audioConfig": {"audioEncoding": "MP3", **({"speakingRate": rate} if rate else {})},
    }
    req = urllib.request.Request(
        "https://texttospeech.googleapis.com/v1/text:synthesize",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "X-Goog-Api-Key": key},
        method="POST")
    with urllib.request.urlopen(req, timeout=120) as r:
        return base64.b64decode(json.load(r)["audioContent"])


def main():
    key = os.environ.get("GOOGLE_TTS_API_KEY")
    if not key:
        sys.exit("GOOGLE_TTS_API_KEY is not set")
    try:
        available = list_voices(key)
    except Exception as e:
        available = None
        print(f"Could not read Google's voice list ({e}); voice names will not be checked first")
    if "--list" in sys.argv:
        if available is None:
            sys.exit(1)
        print(f"{len(available)} {MODEL} voices for {LANG}:")
        for name, gender in sorted(available.items(), key=lambda x: (x[1], x[0])):
            print(f"  {name} ({gender})")
        return
    os.makedirs(OUT, exist_ok=True)
    u = load_usage()
    month = datetime.now(IST).strftime("%Y-%m")
    m = u["months"].setdefault(month, {"chars": 0, "warned": False, "stopped": False, "calls": []})
    failed = False
    for path in sorted(glob.glob("voiceovers/requests/*.json")):
        for r in json.load(open(path)):
            rid = r["id"]
            dest = f"{OUT}/{rid}.mp3"
            if os.path.exists(dest) and not r.get("redo"):
                continue
            try:
                kind, text = spoken_input(r)
            except ValueError as e:
                print(f"{rid}: {e}"); failed = True; continue
            voice = short_name(r.get("voice"))
            if not voice:
                print(f"{rid}: voice {r.get('voice')!r} is not a {MODEL} voice name"); failed = True; continue
            if available is not None and voice not in available:
                print(f"{rid}: Google has no {LANG} {MODEL} voice called {voice}. "
                      f"Available: {', '.join(sorted(available))}"); failed = True; continue
            n = len(text)
            if m["chars"] + n > FREE * STOP_AT:
                print(f"{rid}: skipped, monthly use would pass {int(STOP_AT*100)}% of the free limit")
                if not m["stopped"]:
                    m["stopped"] = True
                    gh_issue(f"Voiceovers stopped: {month} usage reached {int(STOP_AT*100)}%",
                             f"{m['chars']:,} of {FREE:,} free characters used in {month}. "
                             "No more voiceovers will be made until next month.")
                continue
            tries = sum(1 for c in m["calls"] if c["id"] == rid) + 1
            try:
                audio = synth(kind, text, voice, key, r.get("rate"))
            except Exception as e:
                detail = e.read().decode(errors="replace")[:300] if hasattr(e, "read") else ""
                print(f"{rid}: Google TTS failed: {e} {detail}"); failed = True; continue
            open(dest, "wb").write(audio)
            m["chars"] += n
            m["calls"].append({"at": datetime.now(IST).isoformat(timespec="seconds"),
                               "id": rid, "voice": voice, "chars": n, "try": tries})
            print(f"{rid}: {voice}, {n} chars, try {tries}, month total {m['chars']:,}")
            if not m["warned"] and m["chars"] >= FREE * WARN_AT:
                m["warned"] = True
                gh_issue(f"Voiceover usage passed {int(WARN_AT*100)}% this month ({month})",
                         f"{m['chars']:,} of {FREE:,} free characters used. "
                         f"Voiceovers stop at {int(FREE*STOP_AT):,}.")
    save_usage(u)
    pct = m["chars"] / FREE * 100
    print(f"Month {month}: {m['chars']:,} chars ({pct:.1f}% of free limit)")
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
