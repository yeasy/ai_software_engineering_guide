## Companion Projects and Exercises

The [`examples/` directory](https://github.com/yeasy/ai_software_engineering_guide/tree/main/en/examples) contains six Python scripts, a shared test fixture, one sample each of `AGENTS.md`, a skill, and a decision record, and a browser exercise. All five exercises use synthetic data and run offline.

Run the commands below from the `en/` directory. The scripts require Python 3.10 or later with the standard library’s SQLite module. They work in memory or in temporary directories that they remove on exit.

### Building a Local Copy

Use [mdPress](https://github.com/yeasy/mdpress) to preview the book locally or build an offline HTML edition.

```bash
mdpress-cli build --format html --output _book/index.html
```

Include the `examples/` directory with the offline edition so readers can run the exercises.

### Exercise 1. Instructions, Skills, and Isolation (Chapters 3, 4, and 8)

Review the decision records in [Chapter 3](../03_intent/README.md), the guidance on `AGENTS.md` and skills in [Chapter 4](../04_architecture/4.3_repo_knowledge.md), and the discussion of resources outside the workspace in [Chapter 8](../08_multi_agent/8.3_isolation.md). The sample files are `examples/AGENTS.md.example`, `examples/decision.txt`, and `examples/SKILL.md.example`.

1. Start a new agent session. Give the agent only `examples/AGENTS.md.example` and `examples/decision.txt`. Ask which date the reader’s loan history should show. Can the agent follow the project instructions to the decision that settles the question?
2. Run the script below, or have an agent follow the steps in `examples/SKILL.md.example`. The script writes a reader report and a staff report to the same path, one after the other. How does the second overwrite the first and put internal notes in the reader’s file? See what changes when each report has its own working directory.

```bash
python3 examples/evidence.py
```

3. `examples/discount_cases.json` holds the cases from Tables 3-3 and 3-4 in [Section 3.3](../03_intent/3.3_spec_plan.md). The cart, checkout, and returns tests all read it. Run the script to see which case catches each of the seven errors it injects.

```bash
python3 examples/discount.py
```

### Exercise 2. Out-of-Order Writes and Minimal Failing Cases (Chapters 2 and 7)

[Chapter 2](../02_economics/2.4_abstraction.md) weighs duplication against a shared abstraction. [Chapter 7](../07_verification/7.2_independent_acceptance.md) examines out-of-order writes and shows how property-based testing can simplify a counterexample. Before running the script, predict which arrival orders will defeat each of two strategies. “Always overwrite” replaces the saved draft every time. “Keep first arrival” keeps only the first draft it receives.

```bash
python3 examples/verify.py
```

The script compares four ways to handle out-of-order writes. It also checks that two late saves from an earlier session remain recoverable without overwriting the new draft. It then reduces a long sequence of shopping cart operations to three steps that reproduce a failure and checks the fix against 3,298 valid sequences. Finally, it counts the incorrect files produced when one of three copies of an export rule is missed and when internal notes leak into the export.

### Exercise 3. Viewports, Scrolling, and Obscured Controls (Section 7.4)

Open `examples/layout.html` to try the parcel tracking page from the [preface](../README.md) and [Section 7.4](../07_verification/7.4_ui_acceptance.md). At 390 × 844 pixels, compare what a reader sees before scrolling when the page leads with a promotion and when it leads with the tracking form. Select the version with the overlap, enter `QY001`, and scroll to the bottom of the results. The fixed help bar covers the lower 20 pixels of **Track again**. Switch to the corrected layout and compare.

If you have Node.js, Playwright, and Chromium installed, run the following check. It clicks two pixels above the lower edge and checks that the field regains focus. Then it tabs back to the button and checks that the fixed bar leaves the entire button visible.

```bash
node examples/check-layout.cjs
```

### Exercise 4. Scoring, Task Categories, and Delivery Costs (Chapter 9)

[Chapter 9](../09_evals/README.md) shows how to test whether an agent follows critical rules without prompting. It also shows how to locate regressions by task category and include rework in delivery costs.

```bash
python3 examples/eval.py
```

Which regression does the overall pass rate conceal? Pair the old and new versions task by task to find the tasks that newly pass and the ones that regress.

The next script implements McNemar’s test, the paired bootstrap across tasks, and `pass^k` from [Section 9.4](../09_evals/9.4_experiments.md). For your own data, use a unique ID for each task. In `Q01:110`, task Q01 passed twice and then failed. Call `paired_runs` to match the two versions by ID before computing the interval.

```bash
python3 examples/compare.py
```

### Exercise 5. Safe Retries, Permission Checks, and Selective Undo (Chapters 10–12)

The script combines selective recovery after a batch error in [Chapter 10](../10_operations/10.3_recovery.md), permission checks and idempotent retries in [Chapter 11](../11_autonomy/11.2_permissions.md), and the full contact import workflow in [Chapter 12](../12_organization/12.1_end_to_end.md).

```bash
python3 examples/recovery.py
```

Check that the sender blocks unapproved recipients, obsolete reminders, and edited message text, and that retrying an interrupted import creates no duplicates. When you undo a batch, the script skips records that users have since edited, preserving their changes.
