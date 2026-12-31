"""第 3 章练习。按品牌 B 续签前的规则，每单最多减 30 元。"""

import json
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path


CASES = json.loads(
    Path(__file__).with_name("discount_cases.json").read_text(encoding="utf-8")
)
CENT = Decimal("0.01")


def adjust(prices, shares, discount, cent, bug=None):
    """按价格从高到低，每件最多调整一分。同价按原顺序。"""
    remainder = discount - sum(shares)
    if not remainder:
        return
    indices = list(range(len(prices)))
    if bug == "并列时选最后一件":
        indices.reverse()
    indices.sort(key=prices.__getitem__, reverse=True)
    if bug == "差额记在最后一件":
        indices = reversed(range(len(prices)))
    change = cent if remainder > 0 else -cent
    for i in indices:
        if 0 <= shares[i] + change <= prices[i]:
            shares[i] += change
            remainder -= change
            if not remainder:
                return
    raise ValueError("Cannot allocate discount")


def cart(items):
    """购物车试算，以分为单位做整数运算。返回计入门槛金额、各件分摊和还差金额。"""
    threshold, discount = (int(Decimal(CASES[k]) * 100) for k in ("threshold", "discount"))
    cents = [0 if brand in CASES["excluded"] else int(Decimal(price) * 100)
             for brand, price in items]
    eligible = sum(cents)
    shares = [0] * len(items)
    if eligible >= threshold:
        shares = [(2 * c * discount + eligible) // (2 * eligible) for c in cents]
        adjust(cents, shares, discount, 1)
    short = max(threshold - eligible, 0)
    return Decimal(eligible) / 100, [Decimal(s) / 100 for s in shares], Decimal(short) / 100


def checkout(items, bug=None):
    """结算服务，用 Decimal 算分摊，再与购物车共用差额调整规则。bug 用来注入正文中的错误。"""
    threshold, discount = Decimal(CASES["threshold"]), Decimal(CASES["discount"])
    excluded = ["A"] if bug == "漏掉品牌 B" else CASES["excluded"]
    if bug == "仍排除品牌 C":
        excluded = [*excluded, "C"]
    allocation_excluded = [] if bug == "优惠摊到全部商品" else excluded
    if bug == "品牌 B 也分摊优惠":
        allocation_excluded = ["A"]
    prices = [Decimal(price) if brand not in allocation_excluded else Decimal(0) for brand, price in items]
    eligible = sum((Decimal(price) for brand, price in items
                    if brand not in excluded), Decimal(0))
    if bug == "先取整到元再比较":
        eligible = eligible.quantize(Decimal(1), ROUND_HALF_UP)
    reached = eligible > threshold if bug == "满 200 写成大于 200" else eligible >= threshold
    if not reached:
        return [Decimal(0)] * len(items)
    if bug == "每满 200 减 30":
        discount *= eligible // threshold
    total = sum(prices)
    shares = [(discount * p / total).quantize(CENT, ROUND_HALF_UP) for p in prices]
    adjust(prices, shares, discount, CENT, bug)
    return shares


def refund(case, bug=None):
    """退货读取结算落库的实付金额，不重算促销。"""
    index = case["returned"]
    if bug == "退货时重算":
        return Decimal(case["items"][index][1]) - checkout(case["items"])[index]
    return Decimal(case["paid"][index])


def failures(bug=None):
    failed = []
    for case in CASES["orders"]:
        if checkout(case["items"], bug) != [Decimal(s) for s in case["shares"]]:
            failed.append(case["id"])
    for case in CASES["refunds"]:
        if refund(case, bug) != Decimal(case["refund"]):
            failed.append(case["id"])
    return failed


def main():
    if not __debug__:
        raise RuntimeError("请启用 Python 断言")
    for case in CASES["orders"]:
        eligible, shares, short = cart(case["items"])
        assert eligible == Decimal(case["eligible"]), case["id"]
        assert shares == [Decimal(s) for s in case["shares"]], case["id"]
        assert short == Decimal(case.get("short", short)), case["id"]
    assert failures() == []
    print("购物车、结算、退货全部符合共享用例。")
    for bug, expected in {
        "先取整到元再比较": ["M5"],
        "满 200 写成大于 200": ["M6"],
        "优惠摊到全部商品": ["M3", "M8"],
        "差额记在最后一件": ["F1", "F4"],
        "并列时选最后一件": ["F4"],
        "漏掉品牌 B": ["M7", "M8"],
        "仍排除品牌 C": ["M8"],
        "品牌 B 也分摊优惠": ["M8"],
        "每满 200 减 30": ["M9"],
        "退货时重算": ["F3"],
    }.items():
        assert failures(bug) == expected, (bug, failures(bug))
        print(f"注入“{bug}”，被 {'、'.join(expected)} 拦下。")


if __name__ == "__main__":
    main()
