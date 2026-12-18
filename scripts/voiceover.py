"""Make Reel voiceovers with Google Cloud Text-to-Speech (Chirp 3 HD, Hindi India).

Reads request files in voiceovers/requests/*.json. Each file is a list of
{"id": "w2-reel1", "voice": "Zephyr", "text": "..."}. A request whose id
already has an mp3 in voiceovers/audio/ is skipped unless "redo": true.

Every call is logged in tts_usage.json (month, id, voice, characters, try #).
Free tier: 1,000,000 characters a month. Warns at 50% (opens a GitHub issue),
and stops making voiceovers at 90%.
Env: GOOGLE_TTS_API_KEY, GITHUB_TOKEN + GITHUB_REPOSITORY (for the warning issue).
"""
import base64, glob, json, os, sys, urllib.request
from datetime import datetime, timezone, timedelta

FREE = 1_000_000
WARN_AT, STOP_AT = 0.5, 0.9
VOICES = {"Zephyr", "Despina", "Puck", "Orus"}
LANG = "hi-IN"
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


def synth(text, voice, key):
    body = {
        "input": {"text": text},
        "voice": {"languageCode": LANG, "name": f"{LANG}-Chirp3-HD-{voice}"},
        "audioConfig": {"audioEncoding": "MP3"},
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
    os.makedirs(OUT, exist_ok=True)
    u = load_usage()
    month = datetime.now(IST).strftime("%Y-%m")
    m = u["months"].setdefault(month, {"chars": 0, "warned": False, "stopped": False, "calls": []})
    failed = False
    for path in sorted(glob.glob("voiceovers/requests/*.json")):
        for r in json.load(open(path)):
            rid, voice, text = r["id"], r["voice"], r["text"].strip()
            dest = f"{OUT}/{rid}.mp3"
            if os.path.exists(dest) and not r.get("redo"):
                continue
            if voice not in VOICES:
                print(f"{rid}: unknown voice {voice}"); failed = True; continue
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
                audio = synth(text, voice, key)
            except Exception as e:
                print(f"{rid}: Google TTS failed: {e}"); failed = True; continue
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
