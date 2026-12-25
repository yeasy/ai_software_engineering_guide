"""Check that body paragraphs cannot be mistaken for table or figure captions."""

import unittest

import check_project_rules as rules


PAGE = rules.ROOT / "page.md"


class CaptionLikeParagraphTests(unittest.TestCase):
    def issues(self, text):
        return rules.check_caption_like_paragraphs(PAGE, text)

    def test_body_paragraph_opening_with_number_is_reported(self):
        for line in ("表 9-3 是单道题的算法。", "图 5-1 展示流程。", "Table 11-1 groups actions.", "Figure 6-1 shows the path."):
            with self.subTest(line=line):
                issues = self.issues("开头一段。\n\n" + line + "\n")
                self.assertEqual(len(issues), 1)
                self.assertIn("page.md:3:", issues[0])

    def test_captions_and_inline_mentions_pass(self):
        text = "*表 9-3 指标的分化*\n\n*Table 9-3. How the metrics diverge*\n\n从表 9-3 可以看出差别。\n\nAs Table 9-3 shows, they diverge.\n\n```text\n表 9-3 代码块\n```\n"
        self.assertEqual(self.issues(text), [])


if __name__ == "__main__":
    unittest.main()
