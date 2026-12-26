"""第 10、11、12 章的离线练习。全部输入为虚构数据，不连接真实服务。"""

import json
import shutil
import sqlite3
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory


def reminders():
    # 这里的字典模拟独立的邮件服务。重启客户端不影响服务端记录。
    accepted = {}
    approved = {"预约甲": "到书提醒第一版", "预约乙": "到书提醒第一版"}
    waiting = {"预约甲", "预约丙"}

    def send(ticket, template, lose_reply=False):
        if ticket not in approved or ticket not in waiting or template != approved[ticket]:
            raise PermissionError("超出批准范围，或读者已经取书")
        if ticket in accepted:
            raise AssertionError("重复提交同一封提醒")
        accepted[ticket] = template
        if lose_reply:
            raise TimeoutError("服务已受理，应答丢失")

    template = approved["预约甲"]
    for ticket, body in [
        ("预约乙", template), ("预约丙", template), ("预约丙", None), ("预约甲", "改过的正文")
    ]:
        try:
            send(ticket, body)
        except PermissionError:
            continue
        raise AssertionError("不该允许发信")
    assert not accepted
    try:
        send("预约甲", template, lose_reply=True)
    except TimeoutError:
        # 未核实的任务留给人工处理。已受理不等于已送达。
        status = accepted.get("预约甲")
        if status != template:
            raise RuntimeError("无法核实原操作，暂停发送")
    assert accepted == {"预约甲": template}
    print("第11章  拦下四次越权或失效的发送请求。应答丢失后查到一次受理，未重发。")


def restore(root):
    # 文件编号固定。名称存在索引里，正文按内容版本保留。
    live = root / "live"
    live.mkdir()
    (live / "east-v1").write_bytes(b"east:1")
    (live / "west-v1").write_bytes(b"west:1")
    index = live / "index.json"
    initial = {
        "东": {"name": "东门定稿", "version": "east-v1", "rename": 0},
        "西": {"name": "西门定稿", "version": "west-v1", "rename": 0},
    }
    index.write_text(json.dumps(initial), encoding="utf-8")
    backup = shutil.copytree(live, root / "backup")

    files = json.loads(index.read_text(encoding="utf-8"))
    for row in files.values():
        row.update(name="归档" + row["name"], rename=1)
    (live / "east-v2").write_bytes(b"east:2")
    files["东"]["version"] = "east-v2"
    files["西"].update(name="西门签字版", rename=2)
    index.write_text(json.dumps(files), encoding="utf-8")

    # 演练恢复到新位置，只从这份副本取回旧名称。
    restored = shutil.copytree(backup, root / "restored")
    old = json.loads((restored / "index.json").read_text(encoding="utf-8"))
    assert old == initial
    assert (restored / old["东"]["version"]).read_bytes() == b"east:1"
    assert (restored / old["西"]["version"]).read_bytes() == b"west:1"
    (restored / "test").write_bytes(b"ok")
    assert (restored / "test").read_bytes() == b"ok"

    # 单写入者演练。线上需将版本条件与更新放在同一个原子操作里。
    current = json.loads(index.read_text(encoding="utf-8"))
    for key, row in current.items():
        if row["rename"] == 1 and row["name"] == "归档" + old[key]["name"]:
            row.update(name=old[key]["name"], rename=3)
    index.write_text(json.dumps(current), encoding="utf-8")
    result = json.loads(index.read_text(encoding="utf-8"))
    assert result["东"]["name"] == "东门定稿"
    assert (live / result["东"]["version"]).read_bytes() == b"east:2"
    assert result["西"]["name"] == "西门签字版"
    print("第10章  独立副本可读写。只恢复东门旧名，保留新版图纸和西门新名。")


def import_rows(db, book, batch, rows, stop_after=None):
    """rows 是服务端按批次号和选中的原始行号，从自己保存的预览中取出的记录。

    首次确认时登记这份选择，之后同一批次的选择不同就拒绝。这个例子只模拟一个写入者。
    """
    if len({line for line, _, _ in rows}) != len(rows):
        raise ValueError("同一原始行号只能出现一次")
    payload = json.dumps(sorted(rows))
    with db:
        db.execute("INSERT OR IGNORE INTO batches VALUES (?,?,?,0)",
                   (book, batch, payload))
        saved, closed = db.execute(
            "SELECT payload, closed FROM batches WHERE book=? AND batch=?",
            (book, batch)
        ).fetchone()
        if saved != payload:
            raise ValueError("同一批次的内容或选择已改变，请重新确认")
        if closed:
            return

    for line, name, phone in rows:
        key = (book, batch, line)
        with db:
            known = db.execute(
                "SELECT id FROM receipts WHERE book=? AND batch=? AND line=?",
                key
            ).fetchone()
            if known:
                continue
            cursor = db.execute(
                "INSERT INTO contacts(book, name, phone) VALUES (?,?,?)",
                (book, name, phone)
            )
            db.execute("INSERT INTO receipts VALUES (?,?,?,?)",
                       (*key, cursor.lastrowid))
        if line == stop_after:
            raise InterruptedError("本行已提交，进程在发送进度前中断")


def undo(db, book, batch):
    # 此练习没有分组或其他关联。只撤销从未编辑过的本批新增名片。
    with db:
        cursor = db.execute(
            "UPDATE batches SET closed=1 WHERE book=? AND batch=? AND closed=0",
            (book, batch)
        )
        if cursor.rowcount == 0:
            return
        db.execute("""
            DELETE FROM contacts WHERE book=? AND edits=0 AND id IN (
                SELECT id FROM receipts WHERE book=? AND batch=?
            )
        """, (book, book, batch))


def names(db, book):
    return db.execute(
        "SELECT name, phone FROM contacts WHERE book=? ORDER BY id", (book,)
    ).fetchall()


def address_book(root):
    path = root / "contacts.sqlite"
    rows = [(1, "林青", "202"), (2, "周禾", "303")]
    with closing(sqlite3.connect(path)) as db:
        db.executescript("""
            CREATE TABLE contacts(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                book TEXT NOT NULL, name TEXT NOT NULL, phone TEXT NOT NULL,
                edits INTEGER NOT NULL DEFAULT 0
            );
            CREATE TABLE batches(
                book TEXT NOT NULL, batch TEXT NOT NULL, payload TEXT NOT NULL,
                closed INTEGER NOT NULL, PRIMARY KEY(book, batch)
            );
            CREATE TABLE receipts(
                book TEXT NOT NULL, batch TEXT NOT NULL, line INTEGER NOT NULL,
                id INTEGER NOT NULL, PRIMARY KEY(book, batch, line)
            );
            INSERT INTO contacts(book, name, phone) VALUES ('甲','林青','101');
        """)
        try:
            import_rows(db, "甲", "A", rows, stop_after=1)
        except InterruptedError:
            assert names(db, "甲") == [("林青", "101"), ("林青", "202")]
        else:
            raise AssertionError("未能重现中断")

    with closing(sqlite3.connect(path)) as db:
        import_rows(db, "甲", "A", rows)
        import_rows(db, "甲", "A", rows)
        assert names(db, "甲") == [("林青", "101"), ("林青", "202"), ("周禾", "303")]
        # 沿用旧批次号却换了选择，应拒绝，须重新预览。
        try:
            import_rows(db, "甲", "A", rows[:1])
        except ValueError:
            pass
        else:
            raise AssertionError("批次的选择被替换")
        # 另一册使用相同批次号，跳过原文件第二行。
        sample = [(1, "沈安", "501"), (3, "沈安", "503")]
        import_rows(db, "乙", "A", sample)
        with db:
            db.execute("""
                UPDATE contacts SET phone='204', edits=edits+1
                WHERE id=(SELECT id FROM receipts
                          WHERE book='甲' AND batch='A' AND line=1)
            """)
        undo(db, "甲", "A")
        assert names(db, "甲") == [("林青", "101"), ("林青", "204")]
        import_rows(db, "甲", "A", rows)
        assert names(db, "甲") == [("林青", "101"), ("林青", "204")]
        undo(db, "甲", "A")
        assert names(db, "甲") == [("林青", "101"), ("林青", "204")]
        assert names(db, "乙") == [("沈安", "501"), ("沈安", "503")]
        print("第12章  中断重试后共三人。撤销后保留林青 101 和 204，周禾未被重加。")


def main():
    if not __debug__:
        raise RuntimeError("请启用 Python 断言运行演练")
    with TemporaryDirectory() as temp:
        root = Path(temp)
        reminders()
        restore(root)
        address_book(root)


if __name__ == "__main__":
    main()
