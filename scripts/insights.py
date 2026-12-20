#!/usr/bin/env python3
"""Collect performance numbers for posts published in the last N days (default 28).

Writes insights.json: one record per post and platform, with the queue's title,
type, format and publish time, so the weekly content run can plan from results.
Instagram needs instagram_manage_insights on IG_ACCESS_TOKEN.
"""
import json, os, sys
from datetime import datetime, timedelta, timezone
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import publish as P  # reuse call()/fb() and settings

DAYS = int(os.environ.get("INSIGHTS_DAYS", "28"))
IG_METRICS = {
    "carousel": "reach,views,likes,comments,saved,shares,total_interactions,profile_visits,follows",
    "image": "reach,views,likes,comments,saved,shares,total_interactions,profile_visits,follows",
    "reel": "reach,views,likes,comments,saved,shares,total_interactions,ig_reels_avg_watch_time,reels_skip_rate",
    "story": "reach,views,replies,shares,navigation,profile_visits,follows",
}


# Insights can use their own token (a never-expiring Page token with instagram_manage_insights),
# so publishing keeps its IG_ACCESS_TOKEN untouched.
INSIGHTS_TOKEN = os.environ.get("IG_INSIGHTS_TOKEN") or P.TOKEN


def ig_insights(media_id, fmt):
    data = P.call("GET", f"{media_id}/insights", _token=INSIGHTS_TOKEN,
                  metric=IG_METRICS.get(fmt, IG_METRICS["carousel"]))["data"]
    return {d["name"]: (d.get("values") or [{}])[0].get("value", d.get("total_value", {}).get("value")) for d in data}


FB_POST_METRICS = ["post_reactions_by_type_total", "post_clicks", "post_media_view",
                   "post_total_media_view_unique"]


def fb_post_insights(post_id):
    """Page post insights need only read_insights. Each metric is asked for on its
    own, so one retired metric doesn't lose the rest."""
    out = {}
    for m in FB_POST_METRICS:
        try:
            data = P.fb("GET", f"{post_id}/insights", metric=m)["data"]
        except RuntimeError:
            continue
        for d in data:
            v = (d.get("values") or [{}])[0].get("value")
            out[d["name"]] = sum(v.values()) if m == "post_reactions_by_type_total" and isinstance(v, dict) else v
    return out


def fb_stats(post_id):
    """Reading the post itself (reactions, comments, shares) needs
    pages_read_user_content; without it, fall back to post insights."""
    try:
        r = P.fb("GET", post_id, fields="shares,reactions.summary(total_count).limit(0),comments.summary(total_count).limit(0)")
        return {"reactions": r.get("reactions", {}).get("summary", {}).get("total_count"),
                "comments": r.get("comments", {}).get("summary", {}).get("total_count"),
                "shares": (r.get("shares") or {}).get("count", 0), **fb_post_insights(post_id)}
    except RuntimeError as ex:
        if "pages_read_user_content" not in str(ex):
            raise
    stats = fb_post_insights(post_id)
    if not stats:
        raise RuntimeError("Page token lacks pages_read_user_content and no post insights were returned")
    return stats


def main():
    queue = {p["id"]: p for p in json.load(open(P.QUEUE))}
    log = json.load(open(P.LOG))
    since = datetime.now(timezone.utc) - timedelta(days=DAYS)
    out = []
    for e in log:
        if datetime.fromisoformat(e["published_at"]) < since:
            continue
        q = queue.get(e["id"], {})
        fmt = q.get("format") or ("carousel" if len(q.get("images", [])) > 1 else "image")
        rec = dict(id=e["id"], platform=e.get("platform", "instagram"), title=q.get("title"),
                   type=q.get("type"), format=fmt, publish_at=q.get("publish_at"))
        try:
            if rec["platform"] == "instagram" and INSIGHTS_TOKEN:
                rec["metrics"] = ig_insights(e["media_id"], fmt)
            elif rec["platform"] == "facebook" and P.FB_TOKEN:
                rec["metrics"] = fb_stats(e["media_id"])
            else:
                continue
        except Exception as ex:
            rec["error"] = str(ex)[:300]
        out.append(rec)
    json.dump(dict(collected_at=datetime.now(timezone.utc).isoformat(), days=DAYS, posts=out),
              open(os.path.join(P.ROOT, "insights.json"), "w"), indent=1)
    print(f"Collected insights for {len(out)} post/platform entries.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
