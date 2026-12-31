## Companion Projects and Exercises

The [`examples/` directory](https://github.com/yeasy/ai_software_engineering_guide/tree/main/en/examples) contains six Python scripts, a shared test fixture, one sample each of `AGENTS.md`, a skill, and a decision record, and a browser exercise. The exercises use synthetic data. The Python scripts and tracking page run offline without contacting production services.

Run the commands below from the `en/` directory. The scripts require Python 3.10 or later with the standard library’s SQLite module. They work in memory or in temporary directories that they remove on exit.

### Building a Local Copy

From the `en/` directory, use [mdPress](https://github.com/yeasy/mdpress) to build the English edition. Open `_book/index.html` in a browser to read it offline.

```bash
mdpress-cli build --format html --output _book/index.html
```

Include the `examples/` directory with the offline edition so readers can run the exercises.

### Exercise 1. Instructions, Skills, and Isolation (Chapters 3, 4, and 8)

These exercises cover decision records and specifications from [Chapter 3](../03_intent/README.md), repository instructions and skills from [Chapter 4](../04_architecture/4.3_repo_knowledge.md), and resource isolation from [Chapter 8](../08_multi_agent/8.3_isolation.md).

1. Start a fresh agent session with read access to `examples/`. Give it just the path `examples/AGENTS.md.example` as a starting point. Ask which date belongs in the return date field of a reader’s downloaded loan history and why. Check the file access log to see whether the agent followed the instructions to `decision.txt`.
2. Run the script below, or have an agent follow the steps in `examples/SKILL.md.example`. The script writes a reader report and a staff report to the same path, one after the other. How does the second overwrite the first and put internal notes in the reader’s file? See what changes when each report has its own working directory.

```bash
python3 examples/evidence.py
```

3. The cart, checkout, and returns tests share `examples/discount_cases.json`, which holds the cases from Tables 3-3 and 3-4 in [Section 3.3](../03_intent/3.3_spec_plan.md). The cases use the rules in effect before brand B renewed its agreement, with a maximum discount of 30 yuan per order. Run the script to see which cases catch each of the ten errors it injects.

```bash
python3 examples/discount.py
```

### Exercise 2. Out-of-Order Writes and Minimal Failing Cases (Chapters 2 and 7)

[Chapter 2](../02_economics/2.4_abstraction.md) weighs duplication against a shared abstraction. [Chapter 7](../07_verification/7.2_independent_acceptance.md) examines out-of-order writes and shows how property-based testing can simplify a counterexample. Before running the script, predict which arrival orders will defeat each of two strategies. “Always overwrite” replaces the saved draft every time. “Keep first arrival” keeps only the first draft it receives.

```bash
python3 examples/verify.py
```

Compare the four ways of handling out-of-order writes. After reopening the document, can you recover both late drafts from the previous session? Can either overwrite the new draft?

The shopping cart failure takes just three steps to reproduce. The fix should pass checks on 3,298 valid sequences. In the export example, how many files are wrong when the team overlooks the monthly report? How many are wrong when internal notes leak into the export?

### Exercise 3. Viewports, Scrolling, and Obscured Controls (Section 7.4)

The [preface](../README.md) describes a button obscured on a phone. Open `examples/layout.html` to reproduce the problem from [Section 7.4](../07_verification/7.4_ui_acceptance.md).

1. Set the viewport to 390 × 844 pixels. What can you see in layouts A and B before scrolling?
2. Select **Layout B** and **Overlap**. Look up `QY001`, wait for the pickup location details, and scroll to the bottom. The fixed help bar covers about 20 pixels of **Track again**. Does clicking near the bottom edge have the same effect as clicking the center?
3. Select **Fixed**. Repeat the lookup and click each spot again. The entire button should be visible and both clicks should work.

If you have Node.js, Playwright, and Chromium installed, run the following check. It clicks two pixels above the lower edge and checks that the field regains focus. Then it tabs back to the button and checks that the fixed bar leaves the entire button visible.

```bash
node examples/check-layout.cjs
```

### Exercise 4. Scoring, Task Categories, and Delivery Costs (Chapter 9)

As [Chapter 9](../09_evals/README.md) shows, two versions can earn the same score on different tasks. Start with the acceptance records.

```bash
python3 examples/eval.py
```

Both versions passed 8 of the 10 tasks. Which task now passes and which one regressed? In the separate cost example, both approaches cost 360 yuan. Why did the cost per accepted delivery differ?

Now repeat the comparison from [Section 9.4](../09_evals/9.4_experiments.md) with three runs on each of 30 tasks. For example, `Q01:110` means that task Q01 passed twice and then failed.

```bash
python3 examples/compare.py
```

The script lists the eight simulated holdout tasks in `HOLDOUT`. Check each group separately. Which one accounts for the net gain of two passes in the first run?

Combine all 30 tasks to practice the statistical methods. Use the first attempt at each task to run McNemar’s test on the five gains and three losses. Then use all three attempts and the paired bootstrap to estimate the difference in average pass rates. The new version scores about 97% on `pass@3` but only 50% on `pass^3`. How many tasks did it pass at least once? How many did it pass every time?

Change `Q01:111` to `Q01:011` in `NEW` and run the script again. How many tasks does the new version now pass on the first attempt? If you replace the entire dataset, give each task a unique ID. Use matching IDs and categories in both versions and record three runs per task. Update `HOLDOUT` if the IDs change, keeping at least one task in each group.

### Exercise 5. Safe Retries, Permission Checks, and Selective Undo (Chapters 10–12)

Three independent examples cover selective recovery in [Chapter 10](../10_operations/10.3_recovery.md), authorization and retries in [Chapter 11](../11_autonomy/11.2_permissions.md), and interrupted imports and undo in [Chapter 12](../12_organization/12.1_end_to_end.md).

```bash
python3 examples/recovery.py
```

- After the mistaken rename, why does the East Gate drawing get its original name back while the West Gate drawing keeps its new name? Does the later edit to the East Gate drawing survive?
- The sender rejects notices for unapproved recipients, books already picked up, and altered messages. If the service accepts a request but its reply is lost, how does the script establish that it need not resend?
- Retrying the interrupted import creates no duplicates. Why does undo keep both numbers for Lin Qing, 101 and 204, but remove Zhou He?
