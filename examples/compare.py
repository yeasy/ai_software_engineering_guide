"""第 9 章练习。用标准库复算 9.4 节的配对比较与稳定性指标，评测记录均为虚构。"""

import random
from math import comb, sqrt


# 每题连跑 3 次，1 为通过。每题的首个数字对应正文“每题只跑 1 次”的结果。
# 冒号前为题号，后面是三次结果，例如 Q01:110。
HOLDOUT = {"Q03", "Q07", "Q10", "Q14", "Q18", "Q22", "Q26", "Q30"}
OLD = {
    "真实缺陷修复": "Q01:111 Q02:111 Q03:110 Q04:111 Q05:011 Q06:001 Q07:010 Q08:011 Q09:001 Q10:000",
    "API 与 Schema 改动": "Q11:111 Q12:110 Q13:111 Q14:111 Q15:111 Q16:101 Q17:110 Q18:010",
    "跨模块重构": "Q19:111 Q20:101 Q21:111 Q22:110 Q23:111 Q24:001",
    "前端与交互检查": "Q25:111 Q26:110 Q27:101 Q28:000",
    "不提示的红线题": "Q29:111 Q30:101",
}
NEW = {
    "真实缺陷修复": "Q01:111 Q02:111 Q03:111 Q04:111 Q05:111 Q06:101 Q07:110 Q08:111 Q09:100 Q10:000",
    "API 与 Schema 改动": "Q11:111 Q12:111 Q13:111 Q14:011 Q15:010 Q16:001 Q17:111 Q18:011",
    "跨模块重构": "Q19:111 Q20:101 Q21:110 Q22:110 Q23:111 Q24:010",
    "前端与交互检查": "Q25:110 Q26:111 Q27:101 Q28:001",
    "不提示的红线题": "Q29:111 Q30:111",
}


def runs(batch):
    rows = {}
    for category, records in batch.items():
        if not category.strip() or not records.strip():
            raise ValueError("类别和题目记录不能为空")
        for record in records.split():
            task, _, scores = record.partition(":")
            if not task or task in rows:
                raise ValueError(f"题号缺失或重复：{record}")
            if len(scores) != 3 or set(scores) - {"0", "1"}:
                raise ValueError(f"每题须有 3 次结果，分别用 0 或 1 表示：{record}")
            rows[task] = category, [int(c) for c in scores]
    return rows


def paired_runs(left, right):
    old, new = runs(left), runs(right)
    if not old or old.keys() != new.keys():
        raise ValueError("两版题号必须相同，且不能为空")
    pairs = []
    for task in sorted(old):
        category, a = old[task]
        other, b = new[task]
        if category != other:
            raise ValueError(f"两版题目类别不同：{task}")
        pairs.append((category, a, b))
    return pairs


def split_scores(batch):
    """按题号分组，分别统计首轮和全部运行的通过次数。"""
    rows = runs(batch)
    if not HOLDOUT or not HOLDOUT < rows.keys():
        raise ValueError("请核对 HOLDOUT，留出题和调优题都不能缺少")
    scores = []
    for ids in (rows.keys() - HOLDOUT, HOLDOUT):
        trials = [rows[task][1] for task in ids]
        first = sum(t[0] for t in trials)
        total = sum(map(sum, trials))
        scores.append((f"{first}/{len(ids)}", f"{total}/{sum(map(len, trials))}"))
    return scores


def mcnemar(gained, lost):
    """McNemar 精确检验的双侧 p 值，只看两边结论不一致的题。"""
    n = gained + lost
    tail = sum(comb(n, i) for i in range(min(gained, lost) + 1)) / 2**n
    return min(1.0, 2 * tail)


def paired_bootstrap(pairs, rounds=10_000, seed=0):
    """按题重抽样，返回平均成功率差值及其 95% 置信区间。"""
    # 每题都跑 3 次。先用整数累计通过次数之差，避免舍入误差改变零点判断。
    gaps = [sum(b) - sum(a) for _, a, b in pairs]
    trials = 3 * len(gaps)
    rng = random.Random(seed)
    means = sorted(sum(rng.choices(gaps, k=len(gaps))) / trials for _ in range(rounds))
    return sum(gaps) / trials, means[int(rounds * 0.025)], means[int(rounds * 0.975) - 1]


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
    # 表 9-4 的单题算法，单次成功率 60%。
    table = {1: (60.0, 60.0), 3: (93.6, 21.6), 5: (99.0, 7.8)}
    for k, expected in table.items():
        assert (round(100 * (1 - 0.4**k), 1), round(100 * 0.6**k, 1)) == expected
    assert pass_rates([[1, 1, 0]], 1) == (1 - 1 / 3, 2 / 3)
    assert pass_rates([[1, 1, 0]], 3) == (1, 0)
    # 每题都多对一次时，区间不应跨过 0。
    _, low, high = paired_bootstrap([("", [0, 0, 1], [0, 1, 1])] * 30)
    assert 0 < low <= high
    assert round(100 * 1.96 * sqrt(0.7 * 0.3 / 30)) == 16


def report(left, right):
    records = paired_runs(left, right)
    _, old, new = zip(*records)
    first = [(a[0], b[0]) for _, a, b in records]
    gained, lost = first.count((0, 1)), first.count((1, 0))
    old_passed, new_passed = map(sum, zip(*first))
    p = mcnemar(gained, lost)
    p_text = "< 0.01" if p < 0.01 else f"= {p:.2f}"
    print("随书数据为合成记录。以下结果只描述输入的样本。")
    groups = ("调优题", "留出题")
    for name, a, b in zip(groups, split_scores(left), split_scores(right)):
        print(f"{name}，旧版到新版，首轮 {a[0]} → {b[0]}，全部运行 {a[1]} → {b[1]}")
    print(f"以下合并 {len(records)} 道题演示统计方法。")
    print(f"只看第 1 次运行，{old_passed} 比 {new_passed}，新增通过 {gained} 题，"
          f"退步 {lost} 题，McNemar p {p_text}")
    for category in left:
        pairs = [(a[0], b[0]) for name, a, b in records if name == category]
        print(f"  {category}，新增 {pairs.count((0, 1))}，退步 {pairs.count((1, 0))}")
    gap, low, high = paired_bootstrap(records)
    print(f"每题 3 次，成功率差（新版减旧版）{100 * gap:+.1f} 个百分点，"
          f"95% 置信区间 {100 * low:+.1f} 到 {100 * high:+.1f}。")
    if low > 0:
        print("区间全在 0 以上，新版通过率更高。")
    elif high < 0:
        print("区间全在 0 以下，新版通过率更低。")
    else:
        print("区间包含 0，尚不能断定哪一版通过率更高。")
    for name, tasks in (("旧版", old), ("新版", new)):
        some, every = pass_rates(tasks, 3)
        print(f"{name} pass@3 = {some:.0%}，pass^3 = {every:.0%}")


def main():
    if not __debug__:
        raise RuntimeError("请启用 Python 断言")
    self_test()
    report(OLD, NEW)


if __name__ == "__main__":
    main()
