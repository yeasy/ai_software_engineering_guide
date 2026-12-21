"""第 3 章练习。购物车、结算、退货的测试读取同一份 discount_cases.json。"""

import json
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path


CASES = json.loads(
    Path(__file__).with_name("discount_cases.json").read_text(encoding="utf-8")
)
CENT = Decimal("0.01")


def cart(items):
    """购物车试算，以分为单位做整数运算。返回计入门槛金额、各件分摊和还差金额。"""
    threshold, discount = (int(Decimal(CASES[k]) * 100) for k in ("threshold", "discount"))
    cents = [0 if brand in CASES["excluded"] else int(Decimal(price) * 100)
             for brand, price in items]
    eligible = sum(cents)
    shares = [0] * len(items)
    if eligible >= threshold:
        shares = [(2 * c * discount + eligible) // (2 * eligible) for c in cents]
        shares[cents.index(max(cents))] += discount - sum(shares)
    short = max(threshold - eligible, 0)
    return Decimal(eligible) / 100, [Decimal(s) / 100 for s in shares], Decimal(short) / 100


def checkout(items, bug=None):
    """结算服务，用 Decimal 独立实现。返回落库的各件分摊。bug 用来注入正文提到的错误。"""
    threshold, discount = Decimal(CASES["threshold"]), Decimal(CASES["discount"])
    excluded = [] if bug == "优惠摊到全部商品" else CASES["excluded"]
    prices = [Decimal(price) if brand not in excluded else Decimal(0) for brand, price in items]
    eligible = sum((Decimal(price) for brand, price in items
                    if brand not in CASES["excluded"]), Decimal(0))
    if bug == "先取整到元再比较":
        eligible = eligible.quantize(Decimal(1), ROUND_HALF_UP)
    reached = eligible > threshold if bug == "满 200 写成大于 200" else eligible >= threshold
    if not reached:
        return [Decimal(0)] * len(items)
    shares = [(discount * p / sum(prices)).quantize(CENT, ROUND_HALF_UP) for p in prices]
    target = len(items) - 1 if bug == "差额记在最后一件" else prices.index(max(prices))
    shares[target] += discount - sum(shares)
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
        "优惠摊到全部商品": ["M3"],
        "差额记在最后一件": ["F1"],
        "退货时重算": ["F3"],
    }.items():
        assert failures(bug) == expected, (bug, failures(bug))
        print(f"注入“{bug}”，被 {'、'.join(expected)} 拦下。")


if __name__ == "__main__":
    main()
