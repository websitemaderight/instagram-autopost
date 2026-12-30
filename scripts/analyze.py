#!/usr/bin/env python3
"""Print the daily performance reading from reel_results.json (no network, no writes).

Every Reel is shown with its length and the share of it people watched, then short and
voiceover Reels are compared at the same age, so a new Reel is never judged against an old
one. Needs ffprobe for the lengths. Run: python3 scripts/analyze.py
"""
import json, os, subprocess
from statistics import median

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
AGES = ("24h", "72h", "168h")
MIN_REELS = 3  # fewer on either side is not a pattern


def length(video):
    try:
        return float(subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
             os.path.join(ROOT, "docs", "media", video)], stderr=subprocess.DEVNULL))
    except (OSError, ValueError, subprocess.CalledProcessError):
        return None


def held(metrics, seconds):
    """Share of the Reel watched on average, in percent."""
    watch = metrics.get("ig_reels_avg_watch_time")
    return round(watch / 10 / seconds) if watch and seconds else None


def kind(rtype):
    return "voiceover" if "voiceover" in (rtype or "").lower() else "short"


def compare(reels, lengths, age):
    """Medians per kind at one age; None for a kind with no reading yet."""
    out = {}
    for k in ("short", "voiceover"):
        rows = [(r["checkpoints"][age], lengths.get(i)) for i, r in reels.items()
                if kind(r.get("type")) == k and age in r.get("checkpoints", {})]
        shares = [h for m, s in rows if (h := held(m, s)) is not None]
        out[k] = dict(reels=len(rows), reach=median(m.get("reach") or 0 for m, _ in rows),
                      held=median(shares) if shares else None) if rows else None
    return out


def main():
    results = json.load(open(os.path.join(ROOT, "reel_results.json")))
    queue = {p["id"]: p for p in json.load(open(os.path.join(ROOT, "queue.json")))}
    reels = results.get("reels", {})
    lengths = {i: length(queue.get(i, {}).get("video") or "-") for i in reels}
    print("Numbers from", results.get("updated_at"))
    print("\nAccount, last 7 readings")
    for day, a in sorted(results.get("account", {}).items())[-7:]:
        print(" ", day, json.dumps(a, ensure_ascii=False))
    print("\nReels, newest first")
    for i, r in sorted(reels.items(), key=lambda x: x[1]["latest"]["age_h"]):
        m, s = r["latest"], lengths[i]
        print(f"  {i} ({r.get('type')}) live {r['live_ist']} IST, {m['age_h']} h old, "
              f"{round(s) if s else '?'} s long, watched {held(m, s)}%, skipped {m.get('reels_skip_rate')}%, "
              f"reach {m.get('reach')}, likes {m.get('likes')}, comments {m.get('comments')}, "
              f"saves {m.get('saved')}, shares {m.get('shares')}; checkpoints {', '.join(r['checkpoints']) or 'none'}")
    print("\nShort against voiceover, medians at the same age")
    for age in AGES:
        c = compare(reels, lengths, age)
        enough = all(c[k] and c[k]["reels"] >= MIN_REELS for k in c)
        print(f"  {age}: {json.dumps(c)}{'' if enough else '  (too few Reels to call a pattern)'}")


if __name__ == "__main__":
    main()
