"""Chapter 9 exercise. Recompute the paired comparison and reliability measures in Section 9.4.

All evaluation results are synthetic.
"""

import random
from math import comb, sqrt


# Three runs per task, where 1 is a pass. The first digit is the single-run result in Section 9.4.
OLD = {
    "Bug fixes": "111 111 110 111 011 001 010 011 001 000",
    "API and schema changes": "111 110 111 111 111 101 110 010",
    "Refactoring across modules": "111 101 111 110 111 001",
    "Front-end and interaction checks": "111 110 101 000",
    "Critical rules left unstated": "111 101",
}
NEW = {
    "Bug fixes": "111 111 111 111 111 101 110 111 100 000",
    "API and schema changes": "111 111 111 011 010 001 111 011",
    "Refactoring across modules": "111 101 110 110 111 010",
    "Front-end and interaction checks": "110 111 101 001",
    "Critical rules left unstated": "111 111",
}


def runs(batch):
    return [[int(c) for c in task] for tasks in batch.values() for task in tasks.split()]


def mcnemar(gained, lost):
    """Return the two-sided exact McNemar p-value, based only on tasks where the versions disagree."""
    n = gained + lost
    tail = sum(comb(n, i) for i in range(min(gained, lost) + 1)) / 2**n
    return min(1.0, 2 * tail)


def paired_bootstrap(left, right, rounds=10_000, seed=0):
    """Resample tasks and return the mean difference in success rate with its 95% confidence interval."""
    gaps = [sum(b) / len(b) - sum(a) / len(a) for a, b in zip(left, right, strict=True)]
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
    # Table 9-3: a single task with a 60% success rate per attempt.
    table = {1: (60.0, 60.0), 3: (93.6, 21.6), 5: (99.0, 7.8)}
    for k, expected in table.items():
        assert (round(100 * (1 - 0.4**k), 1), round(100 * 0.6**k, 1)) == expected
    assert pass_rates([[1, 1, 0]], 1) == (1 - 1 / 3, 2 / 3)
    assert pass_rates([[1, 1, 0]], 3) == (1, 0)
    # If every task passes one more run, the interval should exclude zero.
    _, low, high = paired_bootstrap([[0, 0, 1]] * 30, [[0, 1, 1]] * 30)
    assert 0 < low <= high
    assert round(100 * 1.96 * sqrt(0.7 * 0.3 / 30)) == 16


def main():
    if not __debug__:
        raise RuntimeError("Enable Python assertions to run this exercise.")
    self_test()
    old, new = runs(OLD), runs(NEW)
    first = [(a[0], b[0]) for a, b in zip(old, new, strict=True)]
    gained, lost = first.count((0, 1)), first.count((1, 0))
    assert (len(first), sum(a for a, _ in first), sum(b for _, b in first)) == (30, 21, 23)
    assert (gained, lost) == (5, 3)
    print("Synthetic results. Do not use them to compare real models.")
    print(f"First run only: 21 vs. 23 passed, {gained} gained, {lost} lost, "
          f"McNemar p = {mcnemar(gained, lost):.2f}")
    for category in OLD:
        pairs = [(a[0], b[0]) for a, b in
                 zip(OLD[category].split(), NEW[category].split(), strict=True)]
        print(f"  {category}: gained {pairs.count(('0', '1'))}, lost {pairs.count(('1', '0'))}")
    gap, low, high = paired_bootstrap(old, new)
    assert low < 0 < high
    print(f"Three runs per task: difference {100 * gap:+.1f} percentage points, "
          f"95% CI {100 * low:+.1f} to {100 * high:+.1f}. It includes zero, so it is not a conclusion.")
    for name, tasks in (("Old", old), ("New", new)):
        some, every = pass_rates(tasks, 3)
        print(f"{name} pass@3 = {some:.0%}, pass^3 = {every:.0%}")


if __name__ == "__main__":
    main()
