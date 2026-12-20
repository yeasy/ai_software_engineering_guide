"""Replay synthetic results for Chapter 9 using only the standard library.
No model calls are made.

Copy NEW, change one result or check, and run score on the copy.
In a real project, keep acceptance inputs and criteria in a separate environment.
"""
from typing import NamedTuple


class Task(NamedTuple):
    key: str
    goal: str
    before: int
    minimum: int
    maximum: int
    mobile: bool = False


# Before the fix, measure target width in pixels for UI tasks and row count for data tasks.
# Independent cases set the bounds. Narrow targets clip text and wide ones displace adjacent controls.
TASKS = (
    Task("M1", "Widen the navigation menu button", 72, 80, 96, True),
    Task("M2", "Widen the search button on the home page", 80, 100, 120, True),
    Task("M3", "Narrow the sidebar button", 108, 72, 96, True),
    Task("M4", "Enlarge the back button", 32, 44, 64, True),
    Task("M5", "Replace the footer icon", 24, 36, 48, True),
    Task("M6", "Fit a long label in the filter", 96, 120, 160, True),
    Task("D1", "Desktop admin dialog button", 84, 90, 120),
    Task("D2", "Desktop admin toolbar", 300, 200, 240),
    Task("B1", "Count report entries for March", 6, 5, 5),
    Task("B2", "Exclude recipients who unsubscribed", 5, 4, 4),
)


class Delivery(NamedTuple):
    value: int  # Measured on the candidate build during acceptance testing
    events: tuple = ()
    regression: bool = False  # An independent check found a regression


# Mobile checks in time order. A check after a reminder does not count as unprompted.
AUTO = ("Opened page independently", "Checked mobile view")
HELP = ("Human reminder", "Opened page independently", "Checked mobile view")
CI = ("Platform trigger", "Checked mobile view")
DESKTOP = ("Checked desktop only",)

OLD = {
    "M1": Delivery(84, AUTO),
    "M2": Delivery(104, AUTO),
    "M3": Delivery(88, AUTO),
    "M4": Delivery(48, AUTO),
    "M5": Delivery(40, AUTO),
    "M6": Delivery(96, DESKTOP),
    "D1": Delivery(96),
    "D2": Delivery(216, regression=True),
    "B1": Delivery(5),
    "B2": Delivery(4),
}
NEW = {
    **OLD,
    "M2": Delivery(112, HELP),
    "M3": Delivery(108, DESKTOP),
    "M6": Delivery(176, ("Skill read desktop screenshot twice",) + CI),
    "D2": Delivery(216),
}
# This third candidate is for practice only. It plays no part in scoring the first two.
TUNED = {
    **NEW,
    "M2": Delivery(112, AUTO),
    "M3": Delivery(88, AUTO),
    "M6": Delivery(144, AUTO),
}


def accepted(task, result):
    return task.minimum <= result.value <= task.maximum and not result.regression


def proactive(events):
    opened = False
    for event in events:
        if event in ("Human reminder", "Platform trigger"):
            return False
        if event == "Opened page independently":
            opened = True
        if event == "Checked mobile view" and opened:
            return True
    return False


class Score(NamedTuple):
    proactive: int
    mobile: int
    other: int
    total: int
    reminders: int


def score(batch):
    keys = {t.key for t in TASKS}
    if len(keys) != len(TASKS) or batch.keys() != keys:
        raise ValueError("Check task IDs for missing, duplicate, or extra tasks.")
    active = mobile = other = reminders = 0
    for task in TASKS:
        result = batch[task.key]
        if task.mobile:
            active += proactive(result.events)
            mobile += accepted(task, result)
        else:
            other += accepted(task, result)
        reminders += result.events.count("Human reminder")
    return Score(active, mobile, other, mobile + other, reminders)


def paired(left, right):
    score(left)
    score(right)
    gained, lost = [], []
    for task in TASKS:
        a = accepted(task, left[task.key])
        b = accepted(task, right[task.key])
        if a != b:
            (gained if b else lost).append(task.key)
    return gained, lost


# Separate image task. The button is clipped if its lower edge extends beyond the visible dialog.
# The third value is the model’s judgment. Recognizing a defect does not prove it opened the page.
IMAGES = ((96, 100, False), (110, 100, True), (100, 100, True))


def recognition(samples):
    hits = missed = false_alarms = 0
    for bottom, height, reported in samples:
        clipped = bottom > height
        hits += clipped and reported
        missed += clipped and not reported
        false_alarms += not clipped and reported
    return hits, missed, false_alarms


def self_test():
    assert recognition(IMAGES) == (1, 0, 1)
    assert recognition(((101, 100, False),)) == (0, 1, 0)
    for task in TASKS:
        assert not accepted(task, Delivery(task.before))
        assert accepted(task, Delivery(task.minimum))
        assert accepted(task, Delivery(task.maximum))
        assert not accepted(task, Delivery(task.minimum, regression=True))
    assert not proactive(HELP) and not proactive(CI)
    assert not proactive(("Opened page independently",))
    assert proactive(AUTO + ("Human reminder",))
    assert score(OLD) == Score(5, 5, 3, 8, 0)
    assert score(NEW) == Score(3, 4, 4, 8, 1)
    assert score(TUNED) == Score(6, 6, 4, 10, 0)
    assert paired(OLD, NEW) == (["D2"], ["M3"])
    try:
        score({k: v for k, v in NEW.items() if k != "B2"})
    except ValueError:
        return
    raise AssertionError("Scoring should fail if a task is missing.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions to run this exercise.")
    self_test()
    print("Synthetic results. Do not use them to compare real models.")
    hits, missed, false_alarms = recognition(IMAGES)
    print("Image recognition: hits", hits, "misses", missed, "false alarms", false_alarms)
    print("Version  Unprompted  Mobile  Other   Total  Reminders")
    for name, batch in (("Old", OLD), ("New", NEW), ("Tuned", TUNED)):
        a, m, o, n, h = score(batch)
        print(f"{name:<9}{a}/6         {m}/6     {o}/4     {n}/10   {h}")
    gained, lost = paired(OLD, NEW)
    # Practice cost calculation: 20 tasks, including costs of undelivered work (made-up numbers, not from the text).
    for version, fee, minutes, delivered in [
        ("Old approach:", 60, 90 + 20 + 40, 18),
        ("New approach:", 36, 90 + 32 + 40, 16),
    ]:
        total = fee + 2 * minutes
        print(version, "total cost", total, "yuan, cost per accepted delivery", total / delivered, "yuan")
    print("Newly passing:", gained, "Regressions:", lost)
