#!/usr/bin/env python3
"""Hold a scheduled publish run until the next Reel's own posting time.

GitHub starts scheduled jobs 15 to 60 minutes late, so publish.yml asks for a run
about an hour before each posting slot and this script waits out the rest. It only
waits when an approved, unposted item is due within MAX_WAIT_MIN minutes, and never
when something from the last day is already late.
"""
import json, os, sys, time
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAX_WAIT_MIN = int(os.environ.get("MAX_WAIT_MIN", "75"))


def seconds_to_wait(queue, log, now, max_wait_min=MAX_WAIT_MIN):
    done = {(e["id"], e.get("platform", "instagram")) for e in log}
    times = [datetime.fromisoformat(p["publish_at"]) for p in queue
             if p.get("approved")
             and any((p["id"], pl) not in done for pl in p.get("platforms", ["instagram", "facebook"]))]
    if any(now - timedelta(days=1) < t <= now for t in times):
        return 0  # something is late: post it straight away; the backup run handles the next one
    ahead = [t for t in times if now < t <= now + timedelta(minutes=max_wait_min)]
    return (min(ahead) - now).total_seconds() if ahead else 0


def main():
    queue = json.load(open(os.path.join(ROOT, "queue.json")))
    log = json.load(open(os.path.join(ROOT, "published.json")))
    secs = seconds_to_wait(queue, log, datetime.now(timezone.utc))
    print(f"Waiting {secs / 60:.0f} min for the next posting time." if secs else "Nothing to wait for.", flush=True)
    if secs:
        time.sleep(secs + 5)
    return 0


if __name__ == "__main__":
    sys.exit(main())
