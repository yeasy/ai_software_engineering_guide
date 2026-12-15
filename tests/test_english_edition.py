"""Check the chapter pairs and links used by the bilingual reader."""

import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EN = ROOT / "en"


def chapters(directory):
    outline = (directory / "SUMMARY.md").read_text(encoding="utf-8")
    return re.findall(r"\]\(([^)]+\.md)\)", outline)


class EnglishEditionTests(unittest.TestCase):
    def test_matching_outline(self):
        self.assertEqual(chapters(ROOT), chapters(EN), "Keep both editions in the same order with identical chapter paths.")

    def test_english_chapters(self):
        for name in chapters(ROOT):
            with self.subTest(chapter=name):
                original = (ROOT / name).read_text(encoding="utf-8")
                translated = (EN / name).read_text(encoding="utf-8")
                for pattern in (r"^#{1,4} ", r"^```\w+", r"^\| *:?-+.*?\| *:?-+", r"^\*(?:图 |表 |Figure |Table )(\d+-\d+)"):
                    self.assertEqual(
                        re.findall(pattern, original, re.MULTILINE),
                        re.findall(pattern, translated, re.MULTILINE),
                        "Check heading levels, code blocks, tables, and numbered captions in en/" + name,
                    )
                for target in re.findall(r"\]\(([^)#]+\.md)\)", original):
                    if "://" not in target:
                        self.assertIn("](" + target + ")", translated, "Restore the cross-reference in en/" + name)
