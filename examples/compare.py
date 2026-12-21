"""第 9 章练习。用标准库复算 9.4 节的配对比较与稳定性指标，评测记录均为虚构。"""

import random
from math import comb, sqrt


# 每题连跑 3 次，1 为通过。每次运行的首个数字对应正文“每题只跑 1 次”的结果。
OLD = {
    "真实缺陷修复": "111 111 110 111 011 001 010 011 001 000",
    "API 与 Schema 改动": "111 110 111 111 111 101 110 010",
    "跨模块重构": "111 101 111 110 111 001",
    "前端与交互检查": "111 110 101 000",
    "不提示的红线题": "111 101",
}
NEW = {
    "真实缺陷修复": "111 111 111 111 111 101 110 111 100 000",
    "API 与 Schema 改动": "111 111 111 011 010 001 111 011",
    "跨模块重构": "111 101 110 110 111 010",
    "前端与交互检查": "110 111 101 001",
    "不提示的红线题": "111 111",
}


def runs(batch):
    return [[int(c) for c in task] for tasks in batch.values() for task in tasks.split()]


def mcnemar(gained, lost):
    """McNemar 精确检验的双侧 p 值，只看两边结论不一致的题。"""
    n = gained + lost
    tail = sum(comb(n, i) for i in range(min(gained, lost) + 1)) / 2**n
    return min(1.0, 2 * tail)


def paired_bootstrap(left, right, rounds=10_000, seed=0):
    """按题重抽样，返回平均成功率差值及其 95% 置信区间。"""
    gaps = [sum(b) / len(b) - sum(a) / len(a) for a, b in zip(left, right, strict=True)]
    rng = random.Random(seed)
    means = sorted(sum(rng.choices(gaps, k=len(gaps))) / len(gaps) for _ in range(rounds))
    return sum(gaps) / len(gaps), means[int(rounds * 0.025)], means[int(rounds * 0.975) - 1]


def pass_rates(tasks, k):
    """每题从 n 次运行中取 k 次，估计 pass@k 与 pass^k，再对题目取平均。"""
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
    # 表 9-3 的单题算法，单次成功率 60%。
    table = {1: (60.0, 60.0), 3: (93.6, 21.6), 5: (99.0, 7.8)}
    for k, expected in table.items():
        assert (round(100 * (1 - 0.4**k), 1), round(100 * 0.6**k, 1)) == expected
    assert pass_rates([[1, 1, 0]], 1) == (1 - 1 / 3, 2 / 3)
    assert pass_rates([[1, 1, 0]], 3) == (1, 0)
    # 每题都多对一次时，区间不应跨过 0。
    _, low, high = paired_bootstrap([[0, 0, 1]] * 30, [[0, 1, 1]] * 30)
    assert 0 < low <= high
    assert round(100 * 1.96 * sqrt(0.7 * 0.3 / 30)) == 16


def main():
    if not __debug__:
        raise RuntimeError("请启用 Python 断言")
    self_test()
    old, new = runs(OLD), runs(NEW)
    first = [(a[0], b[0]) for a, b in zip(old, new, strict=True)]
    gained, lost = first.count((0, 1)), first.count((1, 0))
    assert (len(first), sum(a for a, _ in first), sum(b for _, b in first)) == (30, 21, 23)
    assert (gained, lost) == (5, 3)
    print("合成记录，不能用来比较真实模型。")
    print(f"只看第 1 次运行，21 比 23，新增通过 {gained} 题，退步 {lost} 题，"
          f"McNemar p = {mcnemar(gained, lost):.2f}")
    for category in OLD:
        pairs = [(a[0], b[0]) for a, b in
                 zip(OLD[category].split(), NEW[category].split(), strict=True)]
        print(f"  {category}，新增 {pairs.count(('0', '1'))}，退步 {pairs.count(('1', '0'))}")
    gap, low, high = paired_bootstrap(old, new)
    assert low < 0 < high
    print(f"每题 3 次，成功率差 {100 * gap:+.1f} 个百分点，"
          f"95% 置信区间 {100 * low:+.1f} 到 {100 * high:+.1f}，跨过 0，不能当作结论")
    for name, tasks in (("旧版", old), ("新版", new)):
        some, every = pass_rates(tasks, 3)
        print(f"{name} pass@3 = {some:.0%}，pass^3 = {every:.0%}")


if __name__ == "__main__":
    main()
