"""Run with: python3 -m unittest discover tests"""
import os, sys, unittest
from datetime import datetime
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
from wait_for_slot import seconds_to_wait as wait


def item(i, at, approved=True):
    return dict(id=i, publish_at=f"2026-12-28T{at}:00+05:30", approved=approved)


def now(at):
    return datetime.fromisoformat(f"2026-12-28T{at}:00+05:30")


BOTH = [dict(id="a", platform="instagram"), dict(id="a", platform="facebook")]


class Wait(unittest.TestCase):
    def test_waits_for_the_slot(self):
        self.assertEqual(wait([item("a", "14:00")], [], now("13:40")), 1200)

    def test_too_far_ahead(self):
        self.assertEqual(wait([item("a", "21:30")], [], now("13:40")), 0)

    def test_not_approved_or_already_posted(self):
        self.assertEqual(wait([item("a", "14:00", False)], [], now("13:40")), 0)
        self.assertEqual(wait([item("a", "14:00")], BOTH, now("13:40")), 0)

    def test_late_item_posts_at_once(self):
        self.assertEqual(wait([item("a", "13:30"), item("b", "14:00")], [], now("13:40")), 0)
        self.assertEqual(wait([item("a", "13:30"), item("b", "14:00")], BOTH, now("13:40")), 1200)


if __name__ == "__main__":
    unittest.main()
