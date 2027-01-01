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

    def test_number_must_be_whole(self):
        for t in ["25 hona chahiye", "₹25", "15+10=25!"]:
            self.assertTrue(R.is_right(t, ["25"]), t)
        for t in ["250", "1250 likes", "2 5"]:
            self.assertFalse(R.is_right(t, ["25"]), t)


class Rules(unittest.TestCase):
    """The real answers in replies.json against comments people are likely to write."""
    CASES = {
        "r16-v1": (["30 Feb hota hi nahi", "30feb", "Febuary me 30 din nahi hote", "Date galat hai", "tarikh 😂", "तारीख गलत है", "फ़रवरी", "फेब्रुवारी"],
                   ["mil gayi!", "Naya Fashion Point", "spelling?", "50 customers", "10 बजे", "5 sec me mil gaya", "nice update bro"]),
        "r36-v1": (["के के", "ke ke likha hai", "K K", "“के” दो बार", "ke 2 baar hai", "ke do bar likha", "ke is repeated", "double ke", "Twice ke"],
                   ["20% galat hai", "price galat", "Suit mehnga", "kya baat hai", "saree 800", "kapde ke rate", "koi galti nahi"]),
        "r19-v1": (["Combo mehnga hai", "कॉम्बो", "कोम्बो का price", "15+10 = 25", "Rs25", "25 rs hona chahiye", "₹30 galat", "special wala", "पच्चीस", "samosa chai alag lo to sasta"],
                   ["mil gayi!", "Vada pav 20", "chai ₹10?", "samosa 15 ka", "spelling?", "5 seconds me mil gaya", "250 likes"]),
    }

    def test_real_answers(self):
        rules = json.load(open(os.path.join(P.ROOT, "replies.json")))
        for qid, (right, wrong) in self.CASES.items():
            for t in right:
                self.assertTrue(R.is_right(t, rules[qid]["answers"]), (qid, t))
            for t in wrong:
                self.assertFalse(R.is_right(t, rules[qid]["answers"]), (qid, t))


    NUDGE = {
        "r16-v1": (["Spelling galat hai", "Grand opening", "Naya Fashion Point", "free gift galat hai", "10 बजे", "Sab sahi hai"],
                   ["30 tarikh ko grand opening?", "opening me 30 din", "nice colour", "naya board kab aayega", "mil gayi!", "feb me gift",
                    "30 din nahi hote", "mere shop ki grand opening bhi aane wali hai"]),
        "r19-v1": (["Vada pav 20 galat", "chai ₹10?", "samosa", "garam spelling", "koi galti nahi"],
                   ["samosa chai 15+10", "chai peene ka man ho gaya", "chai mast hai", "samosa aur chai dono sasta", "combo me chai", "₹30 samosa chai"]),
        "r36-v1": (["20% galat hai", "price galat", "suit 1,500", "साड़ी 800", "शनि रवि", "spelling?"],
                   ["sale kab hai", "के के suit", "sabhi prakar me galti", "kapde ke rate", "nice saree", "mujhe ye saree bahut pasand aayi"]),
    }

    def test_nudges(self):
        rules = json.load(open(os.path.join(P.ROOT, "replies.json")))
        for qid, (nudge, quiet) in self.NUDGE.items():
            for t in nudge:
                self.assertTrue(R.is_wrong_guess(t, rules[qid]), (qid, t))
            for t in quiet:
                self.assertFalse(R.is_wrong_guess(t, rules[qid]), (qid, t))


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

    def test_one_nudge_per_person_and_none_after_a_right_answer(self):
        rules = json.load(open(R.RULES))
        rules["b1"].update(wrong=["spelling", "gift"], nudges=["N1", "N2"])
        json.dump(rules, open(R.RULES, "w"))
        data = [dict(id="w1", text="spelling", username="a"), dict(id="w2", text="gift?", username="a"),
                dict(id="w3", text="gift", username="b"), dict(id="r1", text="feb", username="b"),
                dict(id="w4", text="spelling", username="c"), dict(id="w5", text="spelling"),
                dict(id="w6", text="nice", username="d"), dict(id="w7", text="gift", username="websitemaderight")]
        self.pages = {None: dict(data=data)}
        self.assertEqual(R.main(), 0)
        self.assertEqual(self.sent, [("r1/replies", "A"), ("w1/replies", "N1"), ("w4/replies", "N2")])
        self.sent.clear()
        for c in data:  # our replies now show up under the nudged comments
            if c["id"] in ("w1", "w4"):
                c["replies"] = dict(data=[dict(username="websitemaderight")])
        data += [dict(id="w8", text="gift", username="a"), dict(id="r2", text="february", username="c")]
        self.assertEqual(R.main(), 0)
        self.assertEqual(self.sent, [("r2/replies", "B")])  # no second nudge, but a right answer still gets its reply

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
