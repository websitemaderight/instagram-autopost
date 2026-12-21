#!/usr/bin/env python3
"""Publish due, approved posts from queue.json to Instagram.

Instagram: Unified Login system-user token on graph.facebook.com (default) or Instagram Login on graph.instagram.com.
Env:
  IG_ACCESS_TOKEN  long-lived Instagram user access token (GitHub secret)
  MEDIA_BASE_URL   public URL where docs/media is served (GitHub Pages)
  GRAPH_VERSION    optional, default v25.0
  DRY_RUN          "1" to only print what would be posted
  MAX_POSTS        optional cap per platform per run, default 4 (lets missed posts catch up in one run)
  FB_PAGE_ID       optional Facebook Page id; with FB_PAGE_TOKEN, also posts to the Page
  FB_PAGE_TOKEN    long-lived Page access token (GitHub secret)
"""
import json, os, sys, time, urllib.parse, urllib.request
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUEUE = os.path.join(ROOT, "queue.json")
LOG = os.path.join(ROOT, "published.json")
VER = os.environ.get("GRAPH_VERSION", "v25.0")
# IG_API_HOST: "facebook" (default) for Unified Login system-user tokens on graph.facebook.com,
# or "instagram" for Instagram Login user tokens on graph.instagram.com.
IG_HOST = os.environ.get("IG_API_HOST", "facebook")
API = f"https://graph.{'instagram' if IG_HOST == 'instagram' else 'facebook'}.com/{VER}"
IG_USER_ID = os.environ.get("IG_USER_ID", "")
FB_API = f"https://graph.facebook.com/{VER}"
FB_PAGE = os.environ.get("FB_PAGE_ID", "")
FB_TOKEN = os.environ.get("FB_PAGE_TOKEN", "")
TOKEN = os.environ.get("IG_ACCESS_TOKEN", "")
BASE = os.environ.get("MEDIA_BASE_URL", "").rstrip("/")
DRY = os.environ.get("DRY_RUN") == "1"
MAX = int(os.environ.get("MAX_POSTS", "4"))


# Instagram and Facebook use separate tokens and are not linked to each other.
IG_VIA_FB = False


def call(method, path, _api=None, _token=None, **params):
    if _api is None and IG_VIA_FB:
        _api, _token = FB_API, FB_TOKEN
    params["access_token"] = _token or TOKEN
    data = urllib.parse.urlencode(params).encode()
    url = f"{_api or API}/{path}"
    if method == "GET":
        req = urllib.request.Request(url + "?" + data.decode())
    else:
        req = urllib.request.Request(url, data=data, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="replace")
        raise RuntimeError(f"{method} {path} -> HTTP {e.code}: {body}") from None


def wait_ready(container_id, tries=30):
    for _ in range(tries):
        st = call("GET", container_id, fields="status_code,status").get("status_code")
        if st == "FINISHED":
            return
        if st in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"container {container_id} status {st}")
        time.sleep(5)
    raise RuntimeError(f"container {container_id} not ready in time")


def wait_ready_slow(cid):
    wait_ready(cid, tries=60)  # videos take longer to process


def publish(ig_id, post):
    if post.get("format") == "story":
        # Stories carry no caption; stickers (polls, links) cannot be added via the API.
        if post.get("video"):
            params = dict(media_type="STORIES", video_url=f"{BASE}/media/{post['video']}")
        else:
            params = dict(media_type="STORIES", image_url=f"{BASE}/media/{post['images'][0]}")
        cid = call("POST", f"{ig_id}/media", **params)["id"]
        wait_ready_slow(cid)
        return call("POST", f"{ig_id}/media_publish", creation_id=cid)["id"]
    if post.get("format") == "reel":
        params = dict(media_type="REELS", video_url=f"{BASE}/media/{post['video']}",
                      caption=post["caption"], share_to_feed="true")
        if post.get("trial"):
            # Trial Reel: shown to non-followers first. SS_PERFORMANCE graduates it to followers if it does well.
            params.pop("share_to_feed")
            params["trial_params"] = json.dumps({"graduation_strategy": post.get("graduation", "SS_PERFORMANCE")})
        if post.get("audio_name"):
            params["audio_name"] = post["audio_name"]
        if post.get("cover"):
            params["cover_url"] = f"{BASE}/media/{post['cover']}"
        def create(params):
            if post.get("ai_label"):
                # Meta's self-disclosure flag ("AI info" label). Can only be set here, not after publishing.
                try:
                    return call("POST", f"{ig_id}/media", is_ai_generated="true", **params)["id"]
                except RuntimeError as e:
                    if "2207081" in str(e):
                        raise
                    print(f"WARNING: {post['id']}: AI label rejected, posting without it; add the label by hand in the app. {e}")
            return call("POST", f"{ig_id}/media", **params)["id"]
        try:
            cid = create(params)
        except RuntimeError as e:
            # 2207081: account doesn't qualify for Trial Reels yet. Anu (2026-12-21): post a normal Reel instead.
            if "trial_params" not in params or "2207081" not in str(e):
                raise
            print(f"NOTE: {post['id']}: Trial Reels not available for this account yet, posting as a normal Reel")
            params.pop("trial_params")
            params["share_to_feed"] = "true"
            cid = create(params)
        wait_ready_slow(cid)
        return call("POST", f"{ig_id}/media_publish", creation_id=cid)["id"]
    urls = [f"{BASE}/media/{img}" for img in post["images"]]
    if len(urls) == 1:
        cid = call("POST", f"{ig_id}/media", image_url=urls[0], caption=post["caption"])["id"]
    else:
        children = []
        for u in urls[:10]:
            c = call("POST", f"{ig_id}/media", image_url=u, is_carousel_item="true")["id"]
            wait_ready(c)
            children.append(c)
        cid = call("POST", f"{ig_id}/media", media_type="CAROUSEL",
                   children=",".join(children), caption=post["caption"])["id"]
    wait_ready(cid)
    return call("POST", f"{ig_id}/media_publish", creation_id=cid)["id"]


def fb(method, path, **params):
    return call(method, path, _api=FB_API, _token=FB_TOKEN, **params)


def publish_fb(post):
    text = post.get("caption_fb") or post.get("caption", "")
    if post.get("format") == "story":
        if post.get("video"):
            raise RuntimeError("Facebook video Stories are not supported by this job; use an image Story")
        photo = fb("POST", f"{FB_PAGE}/photos", url=f"{BASE}/media/{post['images'][0]}", published="false")["id"]
        return fb("POST", f"{FB_PAGE}/photo_stories", photo_id=photo).get("post_id", photo)
    if post.get("format") == "reel":
        return fb("POST", f"{FB_PAGE}/videos", file_url=f"{BASE}/media/{post['video']}",
                  description=text)["id"]
    urls = [f"{BASE}/media/{img}" for img in post["images"]]
    if len(urls) == 1:
        r = fb("POST", f"{FB_PAGE}/photos", url=urls[0], message=text)
        return r.get("post_id") or r["id"]
    ids = [fb("POST", f"{FB_PAGE}/photos", url=u, published="false")["id"] for u in urls]
    params = {f"attached_media[{i}]": json.dumps({"media_fbid": m}) for i, m in enumerate(ids)}
    return fb("POST", f"{FB_PAGE}/feed", message=text, **params)["id"]


def get_ig_id():
    if IG_USER_ID:
        return IG_USER_ID
    if IG_HOST == "instagram":
        return call("GET", "me", fields="user_id,username")["user_id"]
    accounts = call("GET", "me/assigned_instagram_accounts").get("data", [])
    if not accounts:
        raise RuntimeError("No Instagram account is assigned to this system user token")
    return accounts[0]["id"]


def check():
    """Verify tokens and media hosting without posting anything."""
    ok = True
    if TOKEN:
        try:
            ig = get_ig_id()
            info = call("GET", ig, fields="username,media_count")
            print(f"Instagram OK: @{info.get('username')} (id {ig}, {info.get('media_count')} posts)")
            try:
                lim = call("GET", f"{ig}/content_publishing_limit", fields="quota_usage,config")
                print("Instagram publishing limit:", json.dumps(lim.get("data", lim)))
            except Exception as e:
                print("Instagram publishing-limit check failed (publish permission?):", e)
                ok = False
        except Exception as e:
            print("Instagram FAILED:", e); ok = False
    else:
        print("Instagram: IG_ACCESS_TOKEN not set")
    if FB_PAGE and FB_TOKEN:
        try:
            pg = fb("GET", FB_PAGE, fields="name,tasks")
            print(f"Facebook OK: page '{pg.get('name')}' (id {FB_PAGE})", "tasks:", pg.get("tasks"))
        except Exception as e:
            try:
                pg = fb("GET", FB_PAGE, fields="name")
                print(f"Facebook OK: page '{pg.get('name')}' (id {FB_PAGE})")
            except Exception as e2:
                print("Facebook FAILED:", e2); ok = False
    else:
        print("Facebook: FB_PAGE_ID / FB_PAGE_TOKEN not set")
    queue = json.load(open(QUEUE))
    if queue and BASE:
        first = queue[0].get("images") or [queue[0].get("video")]
        url = f"{BASE}/media/{first[0]}"
        try:
            with urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=30) as r:
                print("Media hosting OK:", url, r.status, r.headers.get("Content-Type"))
        except Exception as e:
            print("Media hosting FAILED:", url, e); ok = False
    return 0 if ok else 1


def main():
    if os.environ.get("CHECK") == "1":
        return check()
    queue = json.load(open(QUEUE))
    log = json.load(open(LOG))
    done = {(e["id"], e.get("platform", "instagram")) for e in log}
    platforms = []
    if TOKEN or IG_VIA_FB:
        platforms.append("instagram")
    if FB_PAGE and FB_TOKEN:
        platforms.append("facebook")
    if DRY and not platforms:
        platforms = ["instagram", "facebook"]
    if not platforms or not BASE:
        print("No platform configured (need IG_ACCESS_TOKEN and/or FB_PAGE_ID+FB_PAGE_TOKEN) or MEDIA_BASE_URL missing", file=sys.stderr)
        return 1
    now = datetime.now(timezone.utc)
    due = [p for p in queue if p.get("approved") and datetime.fromisoformat(p["publish_at"]) <= now
           and any((p["id"], pl) not in done and pl in p.get("platforms", ["instagram", "facebook"]) for pl in platforms)]
    due.sort(key=lambda p: p["publish_at"])
    if not due:
        print("Nothing due.")
        return 0
    if DRY:
        for p in due[:MAX]:
            print("[dry run] would publish", p["id"], p["publish_at"], "to", platforms, [f"{BASE}/media/{i}" for i in (p.get("images") or [p.get("video")])])
        return 0
    ig_id = None
    if "instagram" in platforms:
        if IG_VIA_FB:
            ig_id = fb("GET", FB_PAGE, fields="instagram_business_account")["instagram_business_account"]["id"]
        else:
            ig_id = get_ig_id()
    failed = False
    # Each platform gets its own queue, so a failure on one (e.g. an expired
    # Facebook token) never holds up posts on the other.
    for pl in platforms:
        todo = [p for p in due if (p["id"], pl) not in done and pl in p.get("platforms", ["instagram", "facebook"])]
        for p in todo[:MAX]:
            try:
                media_id = publish(ig_id, p) if pl == "instagram" else publish_fb(p)
                log.append(dict(id=p["id"], platform=pl, media_id=media_id, published_at=datetime.now(timezone.utc).isoformat()))
                print("published", p["id"], "to", pl, media_id)
            except Exception as e:
                print("FAILED", p["id"], pl, e, file=sys.stderr)
                failed = True
                if '"code":190' in str(e):  # token problem: nothing else on this platform will work
                    break
    json.dump(log, open(LOG, "w"), indent=1)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
