#!/usr/bin/env python3
"""Reply under Instagram comments that give the right answer to a puzzle Reel.

Each rule in replies.json belongs to ONE queue item (matched by id through
published.json), so a rule never touches comments on any other post. For every
new comment on that Reel that contains one of the rule's answers, the job posts
a visible reply under the comment. It never sends a private message.

replies.json:  {"<queue id>": {"answers": ["february", ...],
                               "replies": ["...", "..."],      rotated, so replies don't all read the same
                               "days": 14}}                    stop this many days after posting (default 14)
replied.json:  {"<queue id>": ["<comment id>", ...]}           what has been answered, so nobody gets two replies

Instagram needs instagram_manage_comments on the token. Set IG_COMMENTS_TOKEN to use
a separate token for this job; otherwise IG_ACCESS_TOKEN is used.
Env: DRY_RUN "1" prints what would be replied. MAX_REPLIES caps replies per run (default 20).
     CHECK "1" only tests the token: it reads the comments of our newest post and replies to nothing.
"""
import json, os, re, sys, unicodedata
from datetime import datetime, timedelta, timezone
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import publish as P  # reuse call() and settings

RULES = os.path.join(P.ROOT, "replies.json")
STATE = os.path.join(P.ROOT, "replied.json")
TOKEN = os.environ.get("IG_COMMENTS_TOKEN") or P.TOKEN
MAX_REPLIES = int(os.environ.get("MAX_REPLIES", "20"))


def norm(text):
    """Lower case, and without the nukta and other combining marks that people
    type or leave out at random (फ़रवरी / फरवरी), so both spellings match."""
    text = unicodedata.normalize("NFKD", text or "").casefold()
    return "".join(c for c in text if unicodedata.combining(c) in (0, 9))  # 9 is the halant, which must stay


def is_right(text, answers):
    """An answer may sit anywhere in the comment, but only at the start of a word, so
    "date" does not match "update" ("30feb" still matches "feb"). An answer that is
    only a number must be the whole number, so 25 does not match 250 or 1250."""
    t = norm(text)
    for a in map(norm, answers):
        a = a.strip()
        if a and re.search(rf"(?<!\d){a}(?!\d)" if a.isdigit() else rf"(?<![^\W\d_]){re.escape(a)}", t):
            return True
    return False


def comments(media_id):
    """Every top-level comment on one post, with any replies it already has."""
    after = None
    while True:
        params = dict(fields="id,text,username,timestamp,replies{username}", limit="50")
        if after:
            params["after"] = after
        page = P.call("GET", f"{media_id}/comments", _token=TOKEN, **params)
        yield from page.get("data", [])
        after = page.get("paging", {}).get("cursors", {}).get("after")
        if not after or not page.get("paging", {}).get("next"):
            return


def check():
    """Can this token read comments? Reads the newest Instagram post's comments and posts nothing."""
    newest = [e for e in json.load(open(P.LOG)) if e.get("platform", "instagram") == "instagram"][-1]
    try:
        me = P.call("GET", P.get_ig_id(), _token=TOKEN, fields="username").get("username", "")
        n = sum(1 for _ in comments(newest["media_id"]))
    except RuntimeError as e:
        print(f"::error::The token cannot read comments (it needs instagram_manage_comments). {e}", file=sys.stderr)
        return 1
    which = "IG_COMMENTS_TOKEN" if os.environ.get("IG_COMMENTS_TOKEN") else "IG_ACCESS_TOKEN"
    print(f"Comments OK with {which}: @{me}, newest post {newest['id']} has {n} comment(s). Nothing was posted.")
    return 0


def main():
    if os.environ.get("CHECK") == "1":
        return check()
    if not os.path.exists(RULES):
        print("No replies.json, nothing to do.")
        return 0
    rules = json.load(open(RULES))
    log = json.load(open(P.LOG))
    state = json.load(open(STATE)) if os.path.exists(STATE) else {}
    posted = {e["id"]: e for e in log if e.get("platform", "instagram") == "instagram"}
    now = datetime.now(timezone.utc)
    live = []
    for qid, rule in rules.items():
        e = posted.get(qid)
        if not e:
            continue  # not published yet
        if now - datetime.fromisoformat(e["published_at"]) > timedelta(days=rule.get("days", 14)):
            continue
        if not rule.get("answers") or not rule.get("replies"):
            print(f"{qid}: rule has no answers or no replies, skipped")
            continue
        live.append((qid, rule, e["media_id"]))
    if not live:
        print("No puzzle Reel is live right now.")
        return 0
    if not TOKEN:
        print("IG_ACCESS_TOKEN not set", file=sys.stderr)
        return 1
    me = P.call("GET", P.get_ig_id(), _token=TOKEN, fields="username").get("username", "")
    sent, failed = 0, False
    for qid, rule, media_id in live:
        done = state.setdefault(qid, [])
        try:
            for c in comments(media_id):
                if sent >= MAX_REPLIES:
                    break
                if c["id"] in done or c.get("username") == me:
                    continue
                if any(r.get("username") == me for r in c.get("replies", {}).get("data", [])):
                    done.append(c["id"])  # answered already (by hand, or the state file was lost)
                    continue
                if not is_right(c.get("text", ""), rule["answers"]):
                    continue
                msg = rule["replies"][len(done) % len(rule["replies"])]
                if P.DRY:
                    print(f"[dry run] {qid}: would reply to @{c.get('username')} ({c.get('text')!r}): {msg}")
                else:
                    P.call("POST", f"{c['id']}/replies", _token=TOKEN, message=msg)
                    print(f"{qid}: replied to comment {c['id']}")
                    done.append(c["id"])
                sent += 1
        except RuntimeError as e:
            failed = True
            if '"code":10,' in str(e) or '"code":200,' in str(e) or "permission" in str(e).lower():
                print(f"::error::{qid}: the Instagram token cannot read or answer comments. "
                      f"It needs the instagram_manage_comments permission. {e}", file=sys.stderr)
                break
            print(f"FAILED {qid}: {e}", file=sys.stderr)
    if not P.DRY:
        json.dump(state, open(STATE, "w"), indent=1)
    print(f"{sent} repl{'y' if sent == 1 else 'ies'} {'planned' if P.DRY else 'sent'}.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
