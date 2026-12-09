"""练习用的借阅导出与两个工作目录。全部数据为虚构样本。"""
import csv
from pathlib import Path
from tempfile import TemporaryDirectory

LOANS = (
    ("01", "03-10", "03-08", "内部甲"),
    ("02", "03-17", "", "内部乙"),
)


def export(rows, role, dest):
    if role not in ("读者", "馆员"):
        raise ValueError("未知身份")
    with dest.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        for key, due, actual, note in rows:
            fields = [key, actual]
            if role == "馆员":
                fields.append(note)
            writer.writerow(fields)


def read(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.reader(stream))


def trial(root, shared):
    group = []
    for user in ("读者", "馆员"):
        workspace = root / user
        workspace.mkdir()
        target = (root if shared else workspace) / "report.csv"
        export(LOANS, user, target)
        group.append(target)
    reader, staff = map(read, group)
    assert staff == [["01", "03-08", "内部甲"], ["02", "", "内部乙"]]
    return reader == [["01", "03-08"], ["02", ""]]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("请启用 Python 断言")
    for shared in [True, False]:
        with TemporaryDirectory() as folder:
            ok = trial(Path(folder), shared)
            assert ok != shared
            print("共用导出路径" if shared else "分开导出路径",
                  "读者与馆员均通过" if ok else "拦下读者文件中的内部备注")
