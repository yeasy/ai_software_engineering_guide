"""Chapter 9 exercise. Recompute the paired comparison and reliability measures in Section 9.4.

All evaluation results are synthetic.
"""

import random
from math import comb, sqrt


# Three runs per task, where 1 is a pass. The first digit is the single-run result in Section 9.4.
# Task IDs precede the three outcomes, e.g. Q01:110.
HOLDOUT = {"Q03", "Q07", "Q10", "Q14", "Q18", "Q22", "Q26", "Q30"}
OLD = {
    "Bug fixes": "Q01:111 Q02:111 Q03:110 Q04:111 Q05:011 Q06:001 Q07:010 Q08:011 Q09:001 Q10:000",
    "API and schema changes": "Q11:111 Q12:110 Q13:111 Q14:111 Q15:111 Q16:101 Q17:110 Q18:010",
    "Refactoring across modules": "Q19:111 Q20:101 Q21:111 Q22:110 Q23:111 Q24:001",
    "Front-end and interaction checks": "Q25:111 Q26:110 Q27:101 Q28:000",
    "Critical rules left unstated": "Q29:111 Q30:101",
}
NEW = {
    "Bug fixes": "Q01:111 Q02:111 Q03:111 Q04:111 Q05:111 Q06:101 Q07:110 Q08:111 Q09:100 Q10:000",
    "API and schema changes": "Q11:111 Q12:111 Q13:111 Q14:011 Q15:010 Q16:001 Q17:111 Q18:011",
    "Refactoring across modules": "Q19:111 Q20:101 Q21:110 Q22:110 Q23:111 Q24:010",
    "Front-end and interaction checks": "Q25:110 Q26:111 Q27:101 Q28:001",
    "Critical rules left unstated": "Q29:111 Q30:111",
}


def runs(batch):
    rows = {}
    for category, records in batch.items():
        for record in records.split():
            task, scores = record.split(":")
            if not task or task in rows or not scores or set(scores) - {"0", "1"}:
                raise ValueError(f"Invalid or duplicate task: {record}")
            rows[task] = category, [int(c) for c in scores]
    return rows


def paired_runs(left, right):
    old, new = runs(left), runs(right)
    if not old or old.keys() != new.keys():
        raise ValueError("Both versions must contain the same task IDs")
    pairs = []
    for task in sorted(old):
        category, a = old[task]
        other, b = new[task]
        if category != other or len(a) != len(b):
            raise ValueError(f"Different category or run count: {task}")
        pairs.append((category, a, b))
    return pairs


def split_scores(batch):
    """Report first-run and all-run passes separately for tuning and holdout tasks."""
    rows = runs(batch)
    if not HOLDOUT < rows.keys():
        raise ValueError("Missing holdout or tuning tasks")
    scores = []
    for ids in (rows.keys() - HOLDOUT, HOLDOUT):
        trials = [rows[task][1] for task in ids]
        first = sum(t[0] for t in trials)
        total = sum(map(sum, trials))
        scores.append((f"{first}/{len(ids)}", f"{total}/{sum(map(len, trials))}"))
    return scores


def mcnemar(gained, lost):
    """Return the two-sided exact McNemar p-value, based only on tasks where the versions disagree."""
    n = gained + lost
    tail = sum(comb(n, i) for i in range(min(gained, lost) + 1)) / 2**n
    return min(1.0, 2 * tail)


def paired_bootstrap(pairs, rounds=10_000, seed=0):
    """Resample tasks and return the mean difference in success rate with its 95% confidence interval."""
    gaps = [sum(b) / len(b) - sum(a) / len(a) for _, a, b in pairs]
    rng = random.Random(seed)
    means = sorted(sum(rng.choices(gaps, k=len(gaps))) / len(gaps) for _ in range(rounds))
    return sum(gaps) / len(gaps), means[int(rounds * 0.025)], means[int(rounds * 0.975) - 1]


def pass_rates(tasks, k):
    """Estimate pass@k and pass^k from n runs of each task, then average across tasks."""
    some = every = 0
    for task in tasks:
        n, passed = len(task), sum(task)
        some += 1 - comb(n - passed, k) / comb(n, k)
        every += comb(passed, k) / comb(n, k)
    return some / len(tasks), every / len(tasks)


def self_test():
    assert mcnemar(5, 3) == 186 / 256
    assert mcnemar(7, 1) > 0.05 > mcnemar(8, 0)
    assert mcnemar(0, 0) == 1
    # Table 9-4: a single task with a 60% success rate per attempt.
    table = {1: (60.0, 60.0), 3: (93.6, 21.6), 5: (99.0, 7.8)}
    for k, expected in table.items():
        assert (round(100 * (1 - 0.4**k), 1), round(100 * 0.6**k, 1)) == expected
    assert pass_rates([[1, 1, 0]], 1) == (1 - 1 / 3, 2 / 3)
    assert pass_rates([[1, 1, 0]], 3) == (1, 0)
    # If every task passes one more run, the interval should exclude zero.
    _, low, high = paired_bootstrap([("", [0, 0, 1], [0, 1, 1])] * 30)
    assert 0 < low <= high
    assert round(100 * 1.96 * sqrt(0.7 * 0.3 / 30)) == 16


def main():
    if not __debug__:
        raise RuntimeError("Enable Python assertions to run this exercise.")
    self_test()
    records = paired_runs(OLD, NEW)
    _, old, new = zip(*records)
    first = [(a[0], b[0]) for _, a, b in records]
    gained, lost = first.count((0, 1)), first.count((1, 0))
    assert (len(first), sum(a for a, _ in first), sum(b for _, b in first)) == (30, 21, 23)
    assert (gained, lost) == (5, 3)
    print("Synthetic results. Do not use them to compare real models.")
    groups = ("Tuning", "Holdout")
    for name, a, b in zip(groups, split_scores(OLD), split_scores(NEW)):
        print(f"{name}, old to new: first run {a[0]} → {b[0]}, all runs {a[1]} → {b[1]}")
    print("All 30 tasks combined for the statistical examples:")
    print(f"First run only: 21 vs. 23 passed, {gained} gained, {lost} lost, "
          f"McNemar p = {mcnemar(gained, lost):.2f}")
    for category in OLD:
        pairs = [(a[0], b[0]) for name, a, b in records if name == category]
        print(f"  {category}: gained {pairs.count((0, 1))}, lost {pairs.count((1, 0))}")
    gap, low, high = paired_bootstrap(records)
    assert low < 0 < high
    print(f"Three runs per task: difference {100 * gap:+.1f} percentage points, "
          f"95% CI {100 * low:+.1f} to {100 * high:+.1f}. It includes zero, so it is not a conclusion.")
    for name, tasks in (("Old", old), ("New", new)):
        some, every = pass_rates(tasks, 3)
        print(f"{name} pass@3 = {some:.0%}, pass^3 = {every:.0%}")


if __name__ == "__main__":
    main()
