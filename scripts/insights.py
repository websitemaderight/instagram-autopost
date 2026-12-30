#!/usr/bin/env python3
"""Collect performance numbers for posts published in the last N days (default 28).

Writes insights.json: one record per post and platform, with the queue's title,
type, format and publish time, so the weekly content run can plan from results.
Instagram needs instagram_manage_insights on IG_ACCESS_TOKEN.

Also keeps reel_results.json, the history the scheduling decisions use: for every
Instagram Reel, when it really went live and its numbers at about 1, 3 and 7 days
old, so posting times are compared at the same age; plus one account reading a day.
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


def fb_video_stats(video_id):
    """Reels go to the Page as videos, which have no shares field."""
    r = P.fb("GET", video_id, fields="views,likes.summary(true).limit(0),comments.summary(true).limit(0)")
    return {"views": r.get("views"),
            "likes": r.get("likes", {}).get("summary", {}).get("total_count"),
            "comments": r.get("comments", {}).get("summary", {}).get("total_count")}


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


RESULTS = os.path.join(P.ROOT, "reel_results.json")
CHECKPOINTS = {"24h": 24, "72h": 72, "168h": 168}
LATE = 12  # hours after a checkpoint that a reading still counts for it


def update_results(results, posts, now):
    """Add this run's Reel readings to the history. A checkpoint is written once."""
    reels = results.setdefault("reels", {})
    for r in posts:
        if r["platform"] != "instagram" or r["format"] != "reel" or "metrics" not in r:
            continue
        live = datetime.fromisoformat(r["published_at"])
        age = (now - live).total_seconds() / 3600
        ist = live.astimezone(timezone(timedelta(hours=5, minutes=30)))
        rec = reels.setdefault(r["id"], {"checkpoints": {}})
        rec.update(type=r["type"], planned=r["publish_at"], live_ist=ist.strftime("%a %Y-%m-%d %H:%M"),
                   latest=dict(age_h=round(age), **r["metrics"]))
        for name, h in CHECKPOINTS.items():
            if h <= age <= h + LATE:
                rec["checkpoints"].setdefault(name, dict(age_h=round(age), **r["metrics"]))
    return results


ACCOUNT_METRICS = ("views", "accounts_engaged", "total_interactions", "shares", "saves", "profile_links_taps")


def account_reading(now):
    """Followers now, and yesterday's reach split by followers and non-followers.
    Each part is optional: Meta hides some numbers below 100 followers."""
    ig, out = P.get_ig_id(), {}
    try:
        out["followers"] = P.call("GET", ig, _token=INSIGHTS_TOKEN, fields="followers_count").get("followers_count")
    except RuntimeError as ex:
        out["followers_error"] = str(ex)[:200]
    try:
        data = P.call("GET", f"{ig}/insights", _token=INSIGHTS_TOKEN, metric="reach", period="day",
                      metric_type="total_value", breakdown="follow_type",
                      since=int((now - timedelta(days=1)).timestamp()), until=int(now.timestamp()))["data"]
        for b in data[0]["total_value"].get("breakdowns", []):
            out["reach_24h"] = {x["dimension_values"][0]: x["value"] for x in b.get("results", [])}
    except (RuntimeError, KeyError, IndexError) as ex:
        out["reach_error"] = str(ex)[:200]
    for metric in ACCOUNT_METRICS:  # one call each, so one Meta refuses doesn't lose the rest
        try:
            data = P.call("GET", f"{ig}/insights", _token=INSIGHTS_TOKEN, metric=metric, period="day",
                          metric_type="total_value", since=int((now - timedelta(days=1)).timestamp()),
                          until=int(now.timestamp()))["data"]
            out.setdefault("last_24h", {})[metric] = data[0]["total_value"]["value"]
        except (RuntimeError, KeyError, IndexError) as ex:
            print(f"Account metric {metric} not available:", str(ex)[:200])
    return out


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
                   type=q.get("type"), format=fmt, publish_at=q.get("publish_at"),
                   published_at=e["published_at"])
        try:
            if rec["platform"] == "instagram" and INSIGHTS_TOKEN:
                rec["metrics"] = ig_insights(e["media_id"], fmt)
            elif rec["platform"] == "facebook" and P.FB_TOKEN:
                rec["metrics"] = fb_video_stats(e["media_id"]) if fmt == "reel" else fb_stats(e["media_id"])
            else:
                continue
        except Exception as ex:
            rec["error"] = str(ex)[:300]
        out.append(rec)
    json.dump(dict(collected_at=datetime.now(timezone.utc).isoformat(), days=DAYS, posts=out),
              open(os.path.join(P.ROOT, "insights.json"), "w"), indent=1)
    now = datetime.now(timezone.utc)
    results = json.load(open(RESULTS)) if os.path.exists(RESULTS) else {}
    update_results(results, out, now)
    if INSIGHTS_TOKEN:
        try:
            results.setdefault("account", {})[now.date().isoformat()] = account_reading(now)
        except Exception as ex:  # never lose the Reel readings over the account ones
            print("Account reading failed:", ex)
    results["updated_at"] = now.isoformat()
    json.dump(results, open(RESULTS, "w"), indent=1, ensure_ascii=False)
    print(f"Collected insights for {len(out)} post/platform entries.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
