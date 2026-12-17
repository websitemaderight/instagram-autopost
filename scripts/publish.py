#!/usr/bin/env python3
"""Publish due, approved posts from queue.json to Instagram.

Uses the Instagram API with Instagram Login (graph.instagram.com).
Env:
  IG_ACCESS_TOKEN  long-lived Instagram user access token (GitHub secret)
  MEDIA_BASE_URL   public URL where docs/media is served (GitHub Pages)
  GRAPH_VERSION    optional, default v23.0
  DRY_RUN          "1" to only print what would be posted
  MAX_POSTS        optional cap per run, default 1
"""
import json, os, sys, time, urllib.parse, urllib.request
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUEUE = os.path.join(ROOT, "queue.json")
LOG = os.path.join(ROOT, "published.json")
VER = os.environ.get("GRAPH_VERSION", "v23.0")
API = f"https://graph.instagram.com/{VER}"
TOKEN = os.environ.get("IG_ACCESS_TOKEN", "")
BASE = os.environ.get("MEDIA_BASE_URL", "").rstrip("/")
DRY = os.environ.get("DRY_RUN") == "1"
MAX = int(os.environ.get("MAX_POSTS", "1"))


def call(method, path, **params):
    params["access_token"] = TOKEN
    data = urllib.parse.urlencode(params).encode()
    url = f"{API}/{path}"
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


def publish(ig_id, post):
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


def main():
    queue = json.load(open(QUEUE))
    log = json.load(open(LOG))
    done = {e["id"] for e in log}
    now = datetime.now(timezone.utc)
    due = [p for p in queue if p.get("approved") and p["id"] not in done
           and datetime.fromisoformat(p["publish_at"]) <= now]
    due.sort(key=lambda p: p["publish_at"])
    if not due:
        print("Nothing due.")
        return 0
    if DRY:
        for p in due[:MAX]:
            print("[dry run] would publish", p["id"], p["publish_at"], [f"{BASE}/media/{i}" for i in p["images"]])
        return 0
    if not TOKEN or not BASE:
        print("IG_ACCESS_TOKEN and MEDIA_BASE_URL are required", file=sys.stderr)
        return 1
    ig_id = call("GET", "me", fields="user_id,username")["user_id"]
    failed = False
    for p in due[:MAX]:
        try:
            media_id = publish(ig_id, p)
            log.append(dict(id=p["id"], media_id=media_id, published_at=datetime.now(timezone.utc).isoformat()))
            print("published", p["id"], media_id)
        except Exception as e:  # keep going, report failure at the end
            print("FAILED", p["id"], e, file=sys.stderr)
            failed = True
    json.dump(log, open(LOG, "w"), indent=1)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
