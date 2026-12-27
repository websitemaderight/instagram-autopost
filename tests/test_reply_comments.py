"""Run with: python3 -m unittest discover tests. Instagram is faked; nothing is sent."""
import json, os, sys, tempfile, unittest
from datetime import datetime, timedelta, timezone
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import publish as P
import reply_comments as R

ANSWERS = ["february", "feb", "फरवरी"]


class Matching(unittest.TestCase):
    def test_right(self):
        for t in ["30 February!", "FEB 30 😂", "फ़रवरी में 30 तारीख?", "फरवरी", "Its february bro"]:
            self.assertTrue(R.is_right(t, ANSWERS), t)

    def test_wrong(self):
        for t in ["Grand opening spelling", "10 बजे", "", "free gift?", "फ़र्क नहीं दिखा"]:
            self.assertFalse(R.is_right(t, ANSWERS), t)


class Run(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        R.RULES, R.STATE = os.path.join(self.dir, "replies.json"), os.path.join(self.dir, "replied.json")
        P.LOG = os.path.join(self.dir, "published.json")
        R.TOKEN, P.IG_USER_ID, P.DRY, R.MAX_REPLIES = "t", "1", False, 20
        json.dump({"b1": {"answers": ANSWERS, "replies": ["A", "B"]}, "old": {"answers": ANSWERS, "replies": ["A"]},
                   "later": {"answers": ANSWERS, "replies": ["A"]}}, open(R.RULES, "w"))
        now = datetime.now(timezone.utc)
        json.dump([dict(id="b1", platform="instagram", media_id="M1", published_at=now.isoformat()),
                   dict(id="b1", platform="facebook", media_id="F1", published_at=now.isoformat()),
                   dict(id="old", platform="instagram", media_id="M0", published_at=(now - timedelta(days=30)).isoformat()),
                   dict(id="other", platform="instagram", media_id="M9", published_at=now.isoformat())], open(P.LOG, "w"))
        self.sent, self.asked = [], []
        self.pages = {None: dict(data=[
            dict(id="c1", text="30 February", username="a"),
            dict(id="c2", text="nice", username="b"),
            dict(id="c3", text="Feb!", username="websitemaderight"),
            dict(id="c4", text="february", username="c", replies=dict(data=[dict(username="websitemaderight")]))],
            paging=dict(cursors=dict(after="x"), next="u")),
            "x": dict(data=[dict(id="c5", text="फ़रवरी", username="d")], paging=dict(cursors=dict(after="y")))}

        def call(method, path, _api=None, _token=None, **p):
            if method == "GET" and path == "1":
                return dict(username="websitemaderight")
            if method == "GET":
                self.asked.append(path)
                return self.pages[p.get("after")]
            self.sent.append((path, p["message"]))
            return dict(id="r")
        P.call = call

    def test_replies_once_and_only_on_its_own_reel(self):
        self.assertEqual(R.main(), 0)
        self.assertEqual(self.sent, [("c1/replies", "A"), ("c5/replies", "A")])
        self.assertEqual(set(self.asked), {"M1/comments"})  # never the old Reel, another post or Facebook
        self.assertEqual(sorted(json.load(open(R.STATE))["b1"]), ["c1", "c4", "c5"])
        self.sent.clear()
        self.assertEqual(R.main(), 0)
        self.assertEqual(self.sent, [])  # second run: nobody gets a second reply

    def test_dry_run_sends_nothing(self):
        P.DRY = True
        self.assertEqual(R.main(), 0)
        self.assertEqual(self.sent, [])
        self.assertFalse(os.path.exists(R.STATE))

    def test_check_reads_and_posts_nothing(self):
        os.environ["CHECK"] = "1"
        try:
            self.assertEqual(R.main(), 0)
        finally:
            del os.environ["CHECK"]
        self.assertEqual(self.sent, [])
        self.assertEqual(self.asked, ["M9/comments", "M9/comments"])  # the newest post, both pages

    def test_cap(self):
        R.MAX_REPLIES = 1
        R.main()
        self.assertEqual(len(self.sent), 1)


if __name__ == "__main__":
    unittest.main()
