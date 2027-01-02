"""Run both editions of the companion exercises and check the book’s worked examples."""

import io
import json
import re
import runpy
import shutil
import subprocess
import sys
import unittest
from contextlib import redirect_stdout
from decimal import Decimal
from pathlib import Path
from unittest.mock import patch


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
            for name in ("evidence.py", "discount.py", "verify.py", "eval.py", "compare.py", "recovery.py"):
                with self.subTest(edition=edition.name, script=name):
                    result = subprocess.run(
                        [sys.executable, "-X", "utf8", str(edition / "examples" / name)],
                        capture_output=True, text=True, encoding="utf-8",
                    )
                    self.assertEqual(result.returncode, 0, result.stderr)
                    if name == "compare.py":
                        self.assertRegex(result.stdout, r"16/22.*18/22.*50/66.*51/66")
                        self.assertRegex(result.stdout, r"5/8.*5/8.*13/24.*17/24")
                        self.assertRegex(result.stdout, r"21 (?:比|vs\.) 23.*5.*3.*McNemar p = 0\.73")
                        self.assertRegex(result.stdout, r"\+5\.6.*-3\.3.*\+14\.4")

    @unittest.skipUnless(shutil.which("node"), "Requires Node.js with TypeScript support")
    def test_cents_are_checked_before_conversion(self):
        probe = subprocess.run(["node", "-p", 'typeof require("node:module").stripTypeScriptTypes'],
                               text=True, capture_output=True)
        if probe.stdout.strip() != "function":
            self.skipTest("Node.js lacks stripTypeScriptTypes")
        for edition in EDITIONS:
            text = (edition / "04_architecture/4.2_types_invariants.md").read_text(encoding="utf-8")
            functions = re.findall(r"function toCents\(.*?\n\}", text, re.S)
            script = """
const assert = require('node:assert/strict');
const source = require('node:module').stripTypeScriptTypes(process.argv[1]);
const parse = new Function(source + '\\nreturn toCents;')();
assert.throws(() => parse(JSON.parse('199.00000000000001')));
for (const bad of ['199.00000000000001', '-1', '1e2', '', ' 1', '9007199254740992'])
  assert.throws(() => parse(bad));
for (const good of ['0', '199', '9007199254740991']) assert.equal(parse(good), Number(good));
"""
            with self.subTest(edition=edition.name):
                result = subprocess.run(["node", "-e", script, "\n".join(functions)],
                                        text=True, capture_output=True)
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_repeated_trials_match_the_two_tables(self):
        for edition in EDITIONS:
            with self.subTest(edition=edition.name):
                text = (edition / "09_evals/9.4_experiments.md").read_text(encoding="utf-8")
                results = re.findall(r"^\| [甲乙AB] \| ([✓× ]+) \| ([✓× ]+) \| 3/6 \|$", text, re.M)
                self.assertEqual(len(results), 2, "Keep the two models and their trial results in Table 9-4.")
                rates = runpy.run_path(str(edition / "examples/compare.py"))["pass_rates"]
                for row, expected in zip(results, [(0.5, 0.5), (1, 0)]):
                    tasks = [[mark == "✓" for mark in cell.split()] for cell in row]
                    self.assertEqual([len(task) for task in tasks], [3, 3])
                    self.assertEqual(sum(map(sum, tasks)), 3)
                    self.assertEqual(rates(tasks, 3), expected)
                for k in (1, 3, 5):
                    self.assertIn(f"| {k} | {1 - 0.4**k:.1%} | {0.6**k:.1%} |", text,
                                  "Recalculate Table 9-5 from independent trials with p = 0.6.")

    def test_split_scores_match_the_table(self):
        for edition in EDITIONS:
            with self.subTest(edition=edition.name):
                text = (edition / "09_evals/9.4_experiments.md").read_text(encoding="utf-8")
                data = runpy.run_path(str(edition / "examples/compare.py"))
                old, new = (data["split_scores"](data[name]) for name in ("OLD", "NEW"))
                for (first_old, all_old), (first_new, all_new) in zip(old, new):
                    self.assertIn(f"| {first_old} | {first_new} | {all_old} | {all_new} |", text,
                                  "Update Table 9-3 to match the sample data.")

    def test_pairing_depends_on_task_ids_only(self):
        for edition in EDITIONS:
            functions = runpy.run_path(str(edition / "examples/compare.py"))
            old, new = functions["OLD"], functions["NEW"]
            paired = functions["paired_runs"]
            expected = paired(old, new)

            def shuffled(batch):
                return {name: " ".join(reversed(tasks.split()))
                        for name, tasks in reversed(batch.items())}

            self.assertEqual(paired(old, shuffled(new)), expected)
            self.assertEqual(paired(shuffled(old), new), expected)
            split = functions["split_scores"]
            self.assertEqual(split(shuffled(old)), [("16/22", "50/66"), ("5/8", "13/24")])
            self.assertEqual(split(shuffled(new)), [("18/22", "51/66"), ("5/8", "17/24")])
            first = next(iter(new))
            with self.assertRaises(ValueError):
                split({**new, first: new[first].replace("Q03:", "extra:")})
            values = new[first].split()
            for bad in (values[1:], [values[1], *values[1:]], ["extra:111", *values[1:]]):
                with self.assertRaises(ValueError):
                    paired(old, {**new, first: " ".join(bad)})
            for scores in ("01", "1111", "10x"):
                invalid = {**new, first: new[first].replace("Q01:111", f"Q01:{scores}")}
                with self.assertRaises(ValueError):
                    paired(invalid, invalid)

    def test_compare_reports_replacement_scores(self):
        for edition in EDITIONS:
            module = runpy.run_path(str(edition / "examples/compare.py"))
            old, new = module["OLD"].copy(), module["NEW"].copy()

            def render(left, right):
                out = io.StringIO()
                with patch.dict(module["OLD"], left, clear=True), patch.dict(module["NEW"], right, clear=True):
                    with redirect_stdout(out):
                        module["main"]()
                return out.getvalue()

            changed = {k: v.replace("Q01:111", "Q01:011") for k, v in new.items()}
            with self.subTest(edition=edition.name):
                self.assertRegex(render(old, changed), r"21 (?:比|vs\.) 22.*5.*4.*McNemar p = 1\.00")
                improved = {k: " ".join(task[:-2] + "11" for task in v.split()) for k, v in new.items()}
                self.assertRegex(render(old, improved), r"(?s)\+12\.2.*\+32\.2.*(全在 0 以上|above zero)")
                self.assertRegex(render(improved, old), r"(?s)-32\.2.*-12\.2.*(全在 0 以下|below zero)")
                extra = {**old, "Extra": "Q31:101"}
                self.assertRegex(render(extra, extra), r"(?s)31 (道题|tasks).*?(包含 0|includes zero)")

    def test_reopening_fences_off_delayed_saves(self):
        for edition, policy in zip(EDITIONS, ("只收较新稿", "Keep newest revision")):
            save = runpy.run_path(str(edition / "examples/verify.py"))["save"]
            old = [(1, 9, "old 9"), (1, 10, "old 10")]
            for late in (old, old[::-1]):
                with self.subTest(edition=edition.name, late=late):
                    text, conflicts = save([(2, 9, "new"), *late], policy,
                                           session=2, stored=(8, "base"))
                    self.assertEqual(text, "new")
                    self.assertCountEqual(conflicts, old)

    def test_rounding_never_makes_a_line_negative(self):
        for edition in EDITIONS:
            funcs = runpy.run_path(str(edition / "examples/discount.py"))
            for count, price in ((80, "2.50"), (20000, "0.01"), (4000, "0.05")):
                items = [("", price)] * count + [("B", "300.00")]
                with self.subTest(edition=edition.name, count=count):
                    for shares in (funcs["cart"](items)[1], funcs["checkout"](items)):
                        self.assertEqual(sum(shares), Decimal("30"))
                        self.assertEqual(shares[-1], 0)
                        self.assertTrue(all(0 <= x <= Decimal(price) for x in shares))

    def test_fixture_catches_brand_and_price_tie_errors(self):
        for edition in EDITIONS:
            cases = json.loads((edition / FIXTURE).read_text(encoding="utf-8"))
            orders = {case["id"]: case for case in cases["orders"]}
            self.assertEqual(orders["M7"]["items"], [["", "150.00"], ["B", "100.00"]])
            self.assertEqual(orders["M8"]["items"], [["C", "220.00"], ["B", "100.00"]])
            self.assertEqual(orders["M8"]["eligible"], "220.00")
            self.assertEqual(orders["M8"]["shares"], ["30.00", "0.00"])
            self.assertEqual(orders["M9"]["items"], [["", "400.00"]])
            self.assertEqual(orders["M9"]["shares"], ["30.00"])
            self.assertEqual(orders["F4"]["shares"], ["13.96", "13.95", "2.09"])
            refund = next(case for case in cases["refunds"] if case["id"] == "F5")
            self.assertEqual(refund["refund"], "86.04")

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
                    if key in {"F1", "F4"}:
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
