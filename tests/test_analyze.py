"""Run with: python3 -m unittest discover tests"""
import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
from datetime import datetime, timezone
from unittest import mock
import insights
from analyze import compare, held, kind


class Analyze(unittest.TestCase):
    def test_held(self):
        self.assertEqual(held({"ig_reels_avg_watch_time": 7435}, 18.6), 40)
        self.assertIsNone(held({}, 18.6))
        self.assertIsNone(held({"ig_reels_avg_watch_time": 7435}, None))

    def test_kind(self):
        self.assertEqual(kind("Voiceover Reel (selling)"), "voiceover")
        self.assertEqual(kind("Short Reel (funny, non-selling)"), "short")

    def test_compare_uses_only_readings_of_that_age(self):
        m = lambda reach: {"reach": reach, "ig_reels_avg_watch_time": 5000}
        reels = {"a": {"type": "Short Reel", "checkpoints": {"72h": m(10)}},
                 "b": {"type": "Short Reel", "checkpoints": {"72h": m(30), "24h": m(5)}},
                 "c": {"type": "Voiceover Reel", "checkpoints": {"24h": m(7)}}}
        c = compare(reels, {"a": 10, "b": 10, "c": 50}, "72h")
        self.assertEqual(c["short"], {"reels": 2, "reach": 20, "held": 50})
        self.assertIsNone(c["voiceover"])

    def test_one_refused_account_metric_keeps_the_rest(self):
        def call(method, path, **kw):
            if "fields" in kw:
                return {"followers_count": 5}
            if kw["metric"] == "shares":
                raise RuntimeError("not available")
            return {"data": [{"total_value": {"value": 3}}]}
        with mock.patch.object(insights.P, "call", call), mock.patch.object(insights.P, "get_ig_id", lambda: "1"):
            out = insights.account_reading(datetime.now(timezone.utc))
        self.assertEqual(out["followers"], 5)
        self.assertEqual(out["last_24h"]["views"], 3)
        self.assertNotIn("shares", out["last_24h"])


if __name__ == "__main__":
    unittest.main()
