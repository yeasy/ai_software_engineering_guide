"""第 2、7 章练习。用 Python 3.10 或更新版本运行，只使用内存中的虚构数据。"""

import csv
import io
import json
from collections import Counter
from itertools import product


def save(arrivals, policy, *, session=1, stored=None):
    """服务端在打开文档时签发会话号。循环的每一步模拟一次原子校验和写入。"""
    records = {} if stored is None else {stored[0]: stored[1]}
    conflicts = []
    for sender, revision, text in arrivals:
        if sender != session:
            conflicts.append((sender, revision, text))
            continue
        if policy == "保留历史":
            records[revision] = text
        elif (
            policy == "总是覆盖"
            or not records
            or (policy == "只收较新稿" and revision > max(records))
        ):
            records = {revision: text}
    return records[max(records)] if records else None, conflicts


def check_save():
    first = (1, 1, "周五见")
    last = (1, 2, "周五见，带上样书")
    cases = [(first, last), (last, first)]
    print("自动保存　　　　甲先到　乙先到")
    for policy, expected in {
        "总是覆盖": [True, False],
        "只存第一份": [False, True],
        "只收较新稿": [True, True],
        "保留历史": [True, True],
    }.items():
        # 预期值取自编辑者最后的输入，与请求到达顺序无关。
        actual = [save(order, policy)[0] == last[2] for order in cases]
        assert actual == expected, (policy, actual)
        labels = ["通过" if ok else "拒绝" for ok in actual]
        print(policy.ljust(8, "　") + "　　".join(labels))

    late = [(1, 9, "A9"), (1, 10, "A10")]
    for order in (late, late[::-1]):
        text, conflicts = save([(2, 9, "B9"), *order], "只收较新稿",
                               session=2, stored=(8, "A8"))
        assert text == "B9" and conflicts == order
    print("重新打开文档后，新稿仍在，迟到的两稿都能找回。")


def replay(steps, *, fixed=False):
    """每次新建购物车。返回第一次数量差异，另行标记无法执行的步骤。"""
    reference = []  # 参考模型逐本划掉，和实际实现分开记账。
    counts, hidden = {}, set()
    for step in steps:
        if step == "清空":
            reference.clear()
            counts.clear()
            hidden.clear()
            continue
        action, book = step
        if action == "加":
            reference.append(book)
            counts[book] = counts.get(book, 0) + 1
            hidden.discard(book)
        elif book not in reference:
            return "无效步骤", step
        else:
            reference.remove(book)
            if counts[book] > 1:
                counts[book] -= 1
            elif fixed:
                del counts[book]
            else:
                hidden.add(book)  # 错误版本只隐藏行，旧数量仍在。
        visible = {key: n for key, n in counts.items() if key not in hidden}
        expected = Counter(reference)
        if visible != expected:
            return book, expected[book], visible.get(book, 0)
    return None


def shrink(steps):
    """只接受能重现同一差异的删法，先删整段，再删单步。"""
    failure = replay(steps)
    assert failure and failure[0] != "无效步骤"
    width = len(steps) // 2
    while width:
        for start in range(len(steps) - width + 1):
            trial = steps[:start] + steps[start + width:]
            if replay(trial) == failure:
                steps = trial
                break
        else:
            width //= 2
    return steps


def check_cart():
    original = ("加乙", "清空", "加甲", "加乙", "减甲", "加甲")
    assert replay(original) == ("甲", 1, 2)
    assert replay(("减甲", "加甲")) == ("无效步骤", "减甲")
    short = shrink(original)
    assert short == ("加甲", "减甲", "加甲")
    assert replay(original, fixed=True) is None
    print("购物车反例", "、".join(original), "→", "、".join(short))
    actions = ("加甲", "加乙", "减甲", "减乙", "清空")
    checked = 0
    first_failure = None
    for length in range(1, 7):
        for steps in product(actions, repeat=length):
            result = replay(steps, fixed=True)
            if result and result[0] == "无效步骤":
                continue
            assert result is None, (steps, result)
            if first_failure is None and replay(steps):
                first_failure = steps
            checked += 1
    assert first_failure == short, first_failure
    assert checked == 3298, checked
    print(f"修复后通过 {checked} 条长度不超过六步的有效序列。")


ORDERS = [
    {"订单号": "A01", "金额": 1200, "配送区域": "东区", "内部备注": "回访"},
    {"订单号": "B02", "金额": 900, "配送区域": "", "内部备注": "自提"},
]
CHANNELS = ("客户", "客服", "月报")


def separate(channel, *, missed=False):
    """甲把规则分放在三处。切换 missed 可以重现漏改月报。"""
    if channel == "客户":
        return ("订单号", "金额", "配送区域")
    if channel == "客服":
        return ("订单号", "金额", "配送区域")
    if missed:
        return ("订单号", "金额")
    return ("订单号", "金额", "配送区域")


def shared(channel):
    """乙使用同一个对外字段清单。"""
    return ("订单号", "金额", "配送区域")


def export(fields, fmt):
    rows = [{key: order[key] for key in fields} for order in ORDERS]
    if fmt == "JSON":
        return json.dumps(rows, ensure_ascii=False)
    output = io.StringIO(newline="")
    writer = csv.DictWriter(output, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)
    return output.getvalue()


def check_output(fields_for):
    # 用客户约定的样例独立核对列、顺序、值和类型，避免复用挑选规则。
    expected = [
        {"订单号": "A01", "金额": 1200, "配送区域": "东区"},
        {"订单号": "B02", "金额": 900, "配送区域": ""},
    ]
    csv_expected = [
        ["订单号", "金额", "配送区域"],
        ["A01", "1200", "东区"],
        ["B02", "900", ""],
    ]
    failures = []
    for channel, fmt in product(CHANNELS, ("CSV", "JSON")):
        data = export(fields_for(channel), fmt)
        if fmt == "JSON":
            rows = json.loads(data)
            ok = rows == expected and all(
                list(row) == list(expected[0]) and type(row["金额"]) is int
                for row in rows
            )
        else:
            ok = list(csv.reader(io.StringIO(data))) == csv_expected
        if not ok:
            failures.append((channel, fmt))
    return failures


def check_exports():
    for name, implementation in [("甲", separate), ("乙", shared)]:
        failures = check_output(implementation)
        assert not failures, failures
        print(f"导出{name}通过 3 个入口 × 2 种格式 × 2 笔订单。")
    missed = check_output(lambda channel: separate(channel, missed=True))
    assert missed == [("月报", "CSV"), ("月报", "JSON")], missed
    assert len(check_output(lambda channel: tuple(ORDERS[0]))) == 6
    print("漏改月报时发现两份错误文件，误带内部备注时发现六份。")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("请勿使用 -O 或 -OO，练习依赖断言核对结果。")
    check_save()
    check_cart()
    check_exports()
