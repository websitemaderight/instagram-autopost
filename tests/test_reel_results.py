"""Run with: python3 -m unittest discover tests"""
import os, sys, unittest
from datetime import datetime, timedelta, timezone
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
from insights import update_results

LIVE = datetime(2026, 12, 28, 8, 30, tzinfo=timezone.utc)


def reading(reach):
    return [dict(id="a", platform="instagram", format="reel", type="t", publish_at="x",
                 published_at=LIVE.isoformat(), metrics={"reach": reach})]


class Results(unittest.TestCase):
    def test_checkpoints(self):
        r = {}
        for h, reach in [(5, 1), (25, 10), (31, 12), (50, 20), (90, 30)]:
            update_results(r, reading(reach), LIVE + timedelta(hours=h))
        a = r["reels"]["a"]
        self.assertEqual(a["live_ist"], "Mon 2026-12-28 14:00")
        self.assertEqual(a["checkpoints"], {"24h": {"age_h": 25, "reach": 10}})  # first reading kept; 90 h is too late for 72 h
        self.assertEqual(a["latest"], {"age_h": 90, "reach": 30})


if __name__ == "__main__":
    unittest.main()
