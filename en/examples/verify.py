"""Exercises for Chapters 2 and 7. Use Python 3.10 or later. All data is fictional and kept in memory."""

import csv
import io
import json
from collections import Counter
from itertools import product


def save(arrivals, policy, *, session=1, stored=None):
    """The server issued session when the document reopened. Each loop iteration is atomic."""
    records = {} if stored is None else {stored[0]: stored[1]}
    conflicts = []
    for sender, revision, text in arrivals:
        if sender != session:
            conflicts.append((sender, revision, text))
            continue
        if policy == "Keep history":
            records[revision] = text
        elif (
            policy == "Always overwrite"
            or not records
            or (policy == "Keep newest revision" and revision > max(records))
        ):
            records = {revision: text}
    return records[max(records)] if records else None, conflicts


def check_save():
    first = (1, 1, "See you Friday.")
    last = (1, 2, "See you Friday. Bring the sample copy.")
    cases = [(first, last), (last, first)]
    print("Autosave policy       A first   B first")
    for policy, expected in {
        "Always overwrite": [True, False],
        "Keep first arrival": [False, True],
        "Keep newest revision": [True, True],
        "Keep history": [True, True],
    }.items():
        # Expect the last text entered by the editor, regardless of request order.
        actual = [save(order, policy)[0] == last[2] for order in cases]
        assert actual == expected, (policy, actual)
        labels = ["Pass" if ok else "Fail" for ok in actual]
        print(f"{policy:<22}{labels[0]:<10}{labels[1]}")

    late = [(1, 9, "A9"), (1, 10, "A10")]
    for order in (late, late[::-1]):
        text, conflicts = save([(2, 9, "B9"), *order], "Keep newest revision",
                               session=2, stored=(8, "A8"))
        assert text == "B9" and conflicts == order
    print("Reopened document kept the new draft and both conflicting saves.")


def replay(steps, *, fixed=False):
    """Start with an empty cart. Return the first quantity mismatch or flag an invalid step."""
    reference = []  # The independent reference model removes one book at a time.
    counts, hidden = {}, set()
    for step in steps:
        if step == "Clear":
            reference.clear()
            counts.clear()
            hidden.clear()
            continue
        action, book = step
        if action == "+":
            reference.append(book)
            counts[book] = counts.get(book, 0) + 1
            hidden.discard(book)
        elif book not in reference:
            return "Invalid step", step
        else:
            reference.remove(book)
            if counts[book] > 1:
                counts[book] -= 1
            elif fixed:
                del counts[book]
            else:
                hidden.add(book)  # The bug hides the row but keeps the old quantity.
        visible = {key: n for key, n in counts.items() if key not in hidden}
        expected = Counter(reference)
        if visible != expected:
            return book, expected[book], visible.get(book, 0)
    return None


def shrink(steps):
    """Remove chunks, then single steps, only if the same discrepancy persists."""
    failure = replay(steps)
    assert failure and failure[0] != "Invalid step"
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
    original = ("+B", "Clear", "+A", "+B", "-A", "+A")
    assert replay(original) == ("A", 1, 2)
    assert replay(("-A", "+A")) == ("Invalid step", "-A")
    short = shrink(original)
    assert short == ("+A", "-A", "+A")
    assert replay(original, fixed=True) is None
    print("Cart counterexample:", ", ".join(original), "→", ", ".join(short))
    actions = ("+A", "+B", "-A", "-B", "Clear")
    checked = 0
    first_failure = None
    for length in range(1, 7):
        for steps in product(actions, repeat=length):
            result = replay(steps, fixed=True)
            if result and result[0] == "Invalid step":
                continue
            assert result is None, (steps, result)
            if first_failure is None and replay(steps):
                first_failure = steps
            checked += 1
    assert first_failure == short, first_failure
    assert checked == 3298, checked
    print(f"After the fix, all {checked:,} valid sequences of up to six steps passed.")


ORDERS = [
    {"Order ID": "A01", "Amount": 1200, "Delivery zone": "East", "Internal notes": "Follow up"},
    {"Order ID": "B02", "Amount": 900, "Delivery zone": "", "Internal notes": "Pickup"},
]
CHANNELS = ("Customer", "Support", "Monthly report")


def separate(channel, *, missed=False):
    """A keeps three copies of the rule. Set missed to reproduce a missed monthly report update."""
    if channel == "Customer":
        return ("Order ID", "Amount", "Delivery zone")
    if channel == "Support":
        return ("Order ID", "Amount", "Delivery zone")
    if missed:
        return ("Order ID", "Amount")
    return ("Order ID", "Amount", "Delivery zone")


def shared(channel):
    """B uses one shared list of public fields."""
    return ("Order ID", "Amount", "Delivery zone")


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
    # Check columns, order, values, and types against customer examples independently of field selection.
    expected = [
        {"Order ID": "A01", "Amount": 1200, "Delivery zone": "East"},
        {"Order ID": "B02", "Amount": 900, "Delivery zone": ""},
    ]
    csv_expected = [
        ["Order ID", "Amount", "Delivery zone"],
        ["A01", "1200", "East"],
        ["B02", "900", ""],
    ]
    failures = []
    for channel, fmt in product(CHANNELS, ("CSV", "JSON")):
        data = export(fields_for(channel), fmt)
        if fmt == "JSON":
            rows = json.loads(data)
            ok = rows == expected and all(
                list(row) == list(expected[0]) and type(row["Amount"]) is int
                for row in rows
            )
        else:
            ok = list(csv.reader(io.StringIO(data))) == csv_expected
        if not ok:
            failures.append((channel, fmt))
    return failures


def check_exports():
    for name, implementation in [("A", separate), ("B", shared)]:
        failures = check_output(implementation)
        assert not failures, failures
        print(f"Export {name} passed for 3 channels × 2 formats × 2 orders.")
    missed = check_output(lambda channel: separate(channel, missed=True))
    assert missed == [("Monthly report", "CSV"), ("Monthly report", "JSON")], missed
    assert len(check_output(lambda channel: tuple(ORDERS[0]))) == 6
    print("Detected two incorrect files after a missed monthly report update and six with internal notes.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O or -OO. This exercise relies on assertions.")
    check_save()
    check_cart()
    check_exports()
