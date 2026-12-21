"""Run the companion scripts for sections 3.3 and 9.4 and compare the fixture with the book."""

import json
import re
import subprocess
import sys
import unittest
from decimal import Decimal
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EDITIONS = (ROOT, ROOT / "en")
FIXTURE = "examples/discount_cases.json"


def numbers(text):
    return [Decimal(n) for n in re.findall(r"\d+(?:\.\d+)?", text)]


def table_rows(edition):
    text = (edition / "03_intent/3.3_spec_plan.md").read_text(encoding="utf-8")
    rows = re.findall(r"^\| ([MF]\d) \|(.+)\|$", text, re.MULTILINE)
    return {key: [cell.strip() for cell in row.split("|")] for key, row in rows}


class ExampleTests(unittest.TestCase):
    def test_scripts_run(self):
        for edition in EDITIONS:
            for name in ("discount.py", "compare.py"):
                with self.subTest(edition=edition.name, script=name):
                    result = subprocess.run(
                        [sys.executable, "-X", "utf8", str(edition / "examples" / name)],
                        capture_output=True, text=True, encoding="utf-8",
                    )
                    self.assertEqual(result.returncode, 0, result.stderr)

    def test_editions_share_one_fixture(self):
        self.assertEqual(*((edition / FIXTURE).read_bytes() for edition in EDITIONS))

    def test_fixture_matches_tables_3_3_and_3_4(self):
        cases = json.loads((ROOT / FIXTURE).read_text(encoding="utf-8"))
        orders = {case["id"]: case for case in cases["orders"]}
        refunds = {case["id"]: case for case in cases["refunds"]}
        for edition in EDITIONS:
            rows = table_rows(edition)
            self.assertEqual(set(rows), set(orders) | set(refunds))
            for key, order in orders.items():
                with self.subTest(edition=edition.name, case=key):
                    prices = [Decimal(price) for _, price in order["items"]]
                    self.assertEqual(numbers(rows[key][0])[:len(prices)], prices)
                    if key == "F1":
                        self.assertEqual(numbers(rows[key][1])[:3], [Decimal(s) for s in order["shares"]])
                        continue
                    self.assertEqual(numbers(rows[key][1]), [Decimal(order["eligible"])])
                    discount = sum(Decimal(share) for share in order["shares"])
                    expected = discount or Decimal(order.get("short", 0))
                    if expected:
                        self.assertIn(expected, numbers(rows[key][2]))
            for key, case in refunds.items():
                with self.subTest(edition=edition.name, case=key):
                    self.assertIn(Decimal(case["refund"]), numbers(rows[key][1]))


if __name__ == "__main__":
    unittest.main()
