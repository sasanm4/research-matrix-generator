"""Synthetic sample tests."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from matrix import score_source, to_markdown

class TestMatrix(unittest.TestCase):
    def test_official_scores_high(self):
        row = {"type": "official", "date": "2026-12-01",
               "url": "https://example.com", "key_claim": "Sample claim"}
        self.assertEqual(score_source(row), 100)
    def test_undated_blog_scores_low(self):
        self.assertLess(score_source({"type": "blog"}), 50)
    def test_markdown_escapes_pipes(self):
        md = to_markdown([{"title": "A | B", "score": 10}])
        self.assertIn("A \\| B", md)

if __name__ == "__main__":
    unittest.main()
