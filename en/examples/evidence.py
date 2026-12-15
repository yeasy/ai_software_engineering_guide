"""Export fictional loan records from two working directories."""
import csv
from pathlib import Path
from tempfile import TemporaryDirectory

LOANS = (
    ("01", "03-10", "03-08", "Internal note A"),
    ("02", "03-17", "", "Internal note B"),
)


def export(rows, role, dest):
    if role not in ("reader", "librarian"):
        raise ValueError("Unknown role")
    with dest.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        for key, due, actual, note in rows:
            fields = [key, actual]
            if role == "librarian":
                fields.append(note)
            writer.writerow(fields)


def read(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.reader(stream))


def trial(root, shared):
    group = []
    for user in ("reader", "librarian"):
        workspace = root / user
        workspace.mkdir()
        target = (root if shared else workspace) / "report.csv"
        export(LOANS, user, target)
        group.append(target)
    reader, staff = map(read, group)
    assert staff == [["01", "03-08", "Internal note A"], ["02", "", "Internal note B"]]
    return reader == [["01", "03-08"], ["02", ""]]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions to run this exercise.")
    for shared in [True, False]:
        with TemporaryDirectory() as folder:
            ok = trial(Path(folder), shared)
            assert ok != shared
            print("Shared path:" if shared else "Separate paths:",
                  "Both reports passed." if ok else "Detected internal notes in the reader’s file.")
