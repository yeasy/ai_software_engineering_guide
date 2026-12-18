"""Check how the English print build derives child bookmark labels."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from build_english_pdf import section_headings  # noqa: E402


class SectionHeadingTests(unittest.TestCase):
    def test_ignores_headings_inside_code_blocks(self):
        text = "## 4.3 Title\n\n### Real\n\n```markdown\n## Example heading\n```\n\n### Also real\n"
        self.assertEqual(section_headings(text, "4.3 Title"), ["Real", "Also real"])

    def test_ignores_tilde_fences(self):
        text = "## T\n~~~\n### Not a heading\n~~~\n### Kept\n"
        self.assertEqual(section_headings(text, "T"), ["Kept"])


if __name__ == "__main__":
    unittest.main()
