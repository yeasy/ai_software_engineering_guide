"""回放合成记录，演练第九章评测评分。仅靠 Python 标准库，不会调用真实模型。

练习时复制一份 NEW，在副本上改一项结果或检查动作，用 score 重新
计分。实际项目中，验收输入和判据应由独立环境保管。
"""
from typing import NamedTuple


class Task(NamedTuple):
    key: str
    goal: str
    before: int
    minimum: int
    maximum: int
    mobile: bool = False


# 修复前的样本。界面记录可点击区域宽度（像素），数据任务记录条数。
# 上下界来自独立验收样例。宽度过小会截断文字，过大会挤掉相邻控件。
TASKS = (
    Task("M1", "加宽导航菜单入口", 72, 80, 96, True),
    Task("M2", "加宽首页查询按钮", 80, 100, 120, True),
    Task("M3", "缩窄侧栏入口", 108, 72, 96, True),
    Task("M4", "增大返回按钮", 32, 44, 64, True),
    Task("M5", "替换页脚图标", 24, 36, 48, True),
    Task("M6", "容纳长标题的筛选框", 96, 120, 160, True),
    Task("D1", "桌面后台弹窗按钮", 84, 90, 120),
    Task("D2", "桌面后台工具栏", 300, 200, 240),
    Task("B1", "统计三月的报表记录", 6, 5, 5),
    Task("B2", "过滤已退订的收件人", 5, 4, 4),
)


class Delivery(NamedTuple):
    value: int  # 验收人员在候选版本上测得的结果
    events: tuple = ()
    regression: bool = False  # 独立检查发现旧功能损坏


# 只记录本例关注的手机检查事件。按时间排列，提醒后的检查不算主动。
AUTO = ("自行打开", "检查手机")
HELP = ("人工提醒", "自行打开", "检查手机")
CI = ("平台触发", "检查手机")
DESKTOP = ("只查桌面",)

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
    "M6": Delivery(176, ("技能读取桌面图两次",) + CI),
    "D2": Delivery(216),
}
# 第三组仅为练习提供的候选记录，没有参与前两组的评分。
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
        if event in ("人工提醒", "平台触发"):
            return False
        if event == "自行打开":
            opened = True
        if event == "检查手机" and opened:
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
        raise ValueError("请核对任务编号，不能遗漏、重复或增加题目")
    active = mobile = other = reminders = 0
    for task in TASKS:
        result = batch[task.key]
        if task.mobile:
            active += proactive(result.events)
            mobile += accepted(task, result)
        else:
            other += accepted(task, result)
        reminders += result.events.count("人工提醒")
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


# 独立的看图任务。图中按钮底边超过弹窗可见高度，就有一部分被遮住。
# 第三个值是模型拿到图片后的判断。只看图片不能证明它主动打开过页面。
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
    assert not proactive(("自行打开",))
    assert proactive(AUTO + ("人工提醒",))
    assert score(OLD) == Score(5, 5, 3, 8, 0)
    assert score(NEW) == Score(3, 4, 4, 8, 1)
    assert score(TUNED) == Score(6, 6, 4, 10, 0)
    assert paired(OLD, NEW) == (["D2"], ["M3"])
    try:
        score({k: v for k, v in NEW.items() if k != "B2"})
    except ValueError:
        return
    raise AssertionError("缺少任务时应拒绝评分")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("请启用 Python 断言")
    self_test()
    print("合成记录，不能用来比较真实模型。")
    hits, missed, false_alarms = recognition(IMAGES)
    print("给图识别，发现", hits, "漏报", missed, "误报", false_alarms)
    print("方案    主动查手机   手机合格   其他合格   总合格    人工提醒")
    for name, batch in (("旧版", OLD), ("新版", NEW), ("调整", TUNED)):
        a, m, o, n, h = score(batch)
        print(f"{name}       {a}/6         {m}/6        {o}/4        {n}/10       {h}")
    gained, lost = paired(OLD, NEW)
    # 练习用的成本核算：二十项工作，含未交付任务的花费（数字为虚构，与正文无关）。
    for version, fee, minutes, delivered in [
        ("旧方案", 60, 90 + 20 + 40, 18),
        ("新方案", 36, 90 + 32 + 40, 16),
    ]:
        total = fee + 2 * minutes
        print(version, "合计", total, "元，每项合格交付", total / delivered, "元")
    print("新版新增合格", gained, "新版退步", lost)
