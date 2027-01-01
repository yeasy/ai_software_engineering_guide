"""Check how the English print build derives child bookmark labels."""

import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from build_english_pdf import expected_bookmarks, relabel, section_headings  # noqa: E402


class SectionHeadingTests(unittest.TestCase):
    def test_ignores_headings_inside_code_blocks(self):
        text = "## 4.3 Title\n\n### Real\n\n```markdown\n## Example heading\n```\n\n### Also real\n"
        self.assertEqual(section_headings(text, "4.3 Title"), ["Real", "Also real"])

    def test_ignores_tilde_fences(self):
        text = "## T\n~~~\n### Not a heading\n~~~\n### Kept\n"
        self.assertEqual(section_headings(text, "T"), ["Kept"])


class BookmarkTests(unittest.TestCase):
    def bookmark(self, title, *children):
        return SimpleNamespace(title=title, children=list(children))

    def test_restores_spaces_and_keeps_numbers(self):
        with tempfile.TemporaryDirectory() as tmp:
            for name, text in {
                "SUMMARY.md": "- [Chapter 3. Making Tacit Knowledge Verifiable](README.md)\n  - [3.4 Changing Requirements](3.4.md)\n- [Appendix](a.md)\n",
                "README.md": "# Chapter 3\n", "3.4.md": "## 3.4 Changing Requirements\n\n### Common Failures\n", "a.md": "# Appendix\n",
            }.items():
                (Path(tmp) / name).write_text(text, encoding="utf-8")
            expected = expected_bookmarks(Path(tmp))
        section = self.bookmark("3.4 ChangingRequirements", self.bookmark("3.4.1 CommonFailures"))
        pages = [self.bookmark("Chapter 3. Making TacitKnowledge Verifiable", section), self.bookmark("Appendix")]
        relabel(pages, expected)
        self.assertEqual(pages[0].title, "Chapter 3. Making Tacit Knowledge Verifiable")
        self.assertEqual(section.title, "3.4 Changing Requirements")
        self.assertEqual(section.children[0].title, "3.4.1 Common Failures")
        with self.assertRaises(ValueError):
            relabel(pages[:1], expected)
        with self.assertRaises(ValueError):
            relabel(pages[::-1], expected)


if __name__ == "__main__":
    unittest.main()
