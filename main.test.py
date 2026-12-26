"""Tests for the one-sentence entry."""

import re
import unittest

from main import ENTRY


class TestEntry(unittest.TestCase):
    def test_length(self):
        self.assertLessEqual(len(ENTRY), 240)
        self.assertGreaterEqual(len(ENTRY), 130)
        self.assertLessEqual(len(ENTRY), 160)

    def test_one_sentence(self):
        self.assertTrue(ENTRY.endswith("."))
        # One terminal period; no other sentence terminators.
        self.assertEqual(len(re.findall(r"[.!?]", ENTRY)), 1)

    def test_specific_detail(self):
        self.assertIn("mug", ENTRY)
        self.assertIn("alarm", ENTRY)


if __name__ == "__main__":
    unittest.main()
