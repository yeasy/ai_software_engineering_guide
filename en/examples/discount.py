"""Chapter 3 exercise. Cart, checkout, and returns tests read the same discount_cases.json."""

import json
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path


CASES = json.loads(
    Path(__file__).with_name("discount_cases.json").read_text(encoding="utf-8")
)
CENT = Decimal("0.01")


def cart(items):
    """Preview an order using integers in hundredths of a yuan.

    Return the amount toward the threshold, the share per item, and the amount still needed.
    """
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
    """Settle an order with a separate Decimal implementation and return the recorded shares.

    Use bug to inject one of the errors described in Section 3.3.
    """
    threshold, discount = Decimal(CASES["threshold"]), Decimal(CASES["discount"])
    excluded = [] if bug == "allocate to every item" else CASES["excluded"]
    prices = [Decimal(price) if brand not in excluded else Decimal(0) for brand, price in items]
    eligible = sum((Decimal(price) for brand, price in items
                    if brand not in CASES["excluded"]), Decimal(0))
    if bug == "round to whole yuan first":
        eligible = eligible.quantize(Decimal(1), ROUND_HALF_UP)
    reached = eligible > threshold if bug == "require more than 200" else eligible >= threshold
    if not reached:
        return [Decimal(0)] * len(items)
    shares = [(discount * p / sum(prices)).quantize(CENT, ROUND_HALF_UP) for p in prices]
    target = len(items) - 1 if bug == "adjust the last item" else prices.index(max(prices))
    shares[target] += discount - sum(shares)
    return shares


def refund(case, bug=None):
    """Refund the payment recorded at checkout without recalculating the promotion."""
    index = case["returned"]
    if bug == "recalculate on return":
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
        raise RuntimeError("Enable Python assertions to run this exercise.")
    for case in CASES["orders"]:
        eligible, shares, short = cart(case["items"])
        assert eligible == Decimal(case["eligible"]), case["id"]
        assert shares == [Decimal(s) for s in case["shares"]], case["id"]
        assert short == Decimal(case.get("short", short)), case["id"]
    assert failures() == []
    print("Cart, checkout, and returns match every shared case.")
    for bug, expected in {
        "round to whole yuan first": ["M5"],
        "require more than 200": ["M6"],
        "allocate to every item": ["M3"],
        "adjust the last item": ["F1"],
        "recalculate on return": ["F3"],
    }.items():
        assert failures(bug) == expected, (bug, failures(bug))
        print(f"Injected error “{bug}” is caught by {', '.join(expected)}.")


if __name__ == "__main__":
    main()
