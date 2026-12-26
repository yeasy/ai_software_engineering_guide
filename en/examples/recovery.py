"""Offline exercises for Chapters 10–12. All data is fictional. No live services are used."""

import json
import shutil
import sqlite3
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory


def reminders():
    # This dictionary simulates a separate mail service. Its records survive a client restart.
    accepted = {}
    approved = {"Hold A": "Pickup notice v1", "Hold B": "Pickup notice v1"}
    waiting = {"Hold A", "Hold C"}

    def send(ticket, template, lose_reply=False):
        if ticket not in approved or ticket not in waiting or template != approved[ticket]:
            raise PermissionError("The notice is outside the approval scope or the reader has collected the book.")
        if ticket in accepted:
            raise AssertionError("Duplicate notice submitted.")
        accepted[ticket] = template
        if lose_reply:
            raise TimeoutError("The service accepted the request, but the reply was lost.")

    template = approved["Hold A"]
    for ticket, body in [
        ("Hold B", template), ("Hold C", template), ("Hold C", None), ("Hold A", "Revised message")
    ]:
        try:
            send(ticket, body)
        except PermissionError:
            continue
        raise AssertionError("The sender should have blocked this notice.")
    assert not accepted
    try:
        send("Hold A", template, lose_reply=True)
    except TimeoutError:
        # Leave unverified requests for manual review. Acceptance does not confirm delivery.
        status = accepted.get("Hold A")
        if status != template:
            raise RuntimeError("Cannot verify the original request. Sending paused.")
    assert accepted == {"Hold A": template}
    print("Chapter 11. Blocked four unauthorized or obsolete requests. After a lost reply, confirmed one acceptance and did not resend.")


def restore(root):
    # File IDs are stable. The index stores names and each version retains its own content.
    live = root / "live"
    live.mkdir()
    (live / "east-v1").write_bytes(b"east:1")
    (live / "west-v1").write_bytes(b"west:1")
    index = live / "index.json"
    initial = {
        "east": {"name": "East Gate final", "version": "east-v1", "rename": 0},
        "west": {"name": "West Gate final", "version": "west-v1", "rename": 0},
    }
    index.write_text(json.dumps(initial), encoding="utf-8")
    backup = shutil.copytree(live, root / "backup")

    files = json.loads(index.read_text(encoding="utf-8"))
    for row in files.values():
        row.update(name="Archived " + row["name"], rename=1)
    (live / "east-v2").write_bytes(b"east:2")
    files["east"]["version"] = "east-v2"
    files["west"].update(name="West Gate signed", rename=2)
    index.write_text(json.dumps(files), encoding="utf-8")

    # Restore to a separate location and retrieve only the old names from the copy.
    restored = shutil.copytree(backup, root / "restored")
    old = json.loads((restored / "index.json").read_text(encoding="utf-8"))
    assert old == initial
    assert (restored / old["east"]["version"]).read_bytes() == b"east:1"
    assert (restored / old["west"]["version"]).read_bytes() == b"west:1"
    (restored / "test").write_bytes(b"ok")
    assert (restored / "test").read_bytes() == b"ok"

    # Single writer only. In production, check the version and update the record atomically.
    current = json.loads(index.read_text(encoding="utf-8"))
    for key, row in current.items():
        if row["rename"] == 1 and row["name"] == "Archived " + old[key]["name"]:
            row.update(name=old[key]["name"], rename=3)
    index.write_text(json.dumps(current), encoding="utf-8")
    result = json.loads(index.read_text(encoding="utf-8"))
    assert result["east"]["name"] == "East Gate final"
    assert (live / result["east"]["version"]).read_bytes() == b"east:2"
    assert result["west"]["name"] == "West Gate signed"
    print("Chapter 10. Verified reads and writes on the copy. Restored only the East Gate name, keeping the revised drawing and the new West Gate name.")


def import_rows(db, book, batch, rows, stop_after=None):
    """The server retrieves rows from its saved preview by batch ID and selected source line numbers.

    Record the first confirmed selection and reject changes within that batch.
    This example assumes a single writer.
    """
    if len({line for line, _, _ in rows}) != len(rows):
        raise ValueError("Source line numbers must be unique.")
    payload = json.dumps(sorted(rows))
    with db:
        db.execute("INSERT OR IGNORE INTO batches VALUES (?,?,?,0)",
                   (book, batch, payload))
        saved, closed = db.execute(
            "SELECT payload, closed FROM batches WHERE book=? AND batch=?",
            (book, batch)
        ).fetchone()
        if saved != payload:
            raise ValueError("Batch contents or selection changed. Confirm again.")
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
            raise InterruptedError("Row committed. Process interrupted before reporting progress.")


def undo(db, book, batch):
    # No groups or links in this exercise. Undo only unedited contacts created in this batch.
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
    rows = [(1, "Lin Qing", "202"), (2, "Zhou He", "303")]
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
            INSERT INTO contacts(book, name, phone) VALUES ('Book A','Lin Qing','101');
        """)
        try:
            import_rows(db, "Book A", "A", rows, stop_after=1)
        except InterruptedError:
            assert names(db, "Book A") == [("Lin Qing", "101"), ("Lin Qing", "202")]
        else:
            raise AssertionError("Failed to reproduce the interruption.")

    with closing(sqlite3.connect(path)) as db:
        import_rows(db, "Book A", "A", rows)
        import_rows(db, "Book A", "A", rows)
        assert names(db, "Book A") == [("Lin Qing", "101"), ("Lin Qing", "202"), ("Zhou He", "303")]
        # Reject a new selection under the same batch ID. Require a new preview.
        try:
            import_rows(db, "Book A", "A", rows[:1])
        except ValueError:
            pass
        else:
            raise AssertionError("The batch selection was replaced.")
        # Reuse the batch ID in a different address book and skip source line two.
        sample = [(1, "Shen An", "501"), (3, "Shen An", "503")]
        import_rows(db, "Book B", "A", sample)
        with db:
            db.execute("""
                UPDATE contacts SET phone='204', edits=edits+1
                WHERE id=(SELECT id FROM receipts
                          WHERE book='Book A' AND batch='A' AND line=1)
            """)
        undo(db, "Book A", "A")
        assert names(db, "Book A") == [("Lin Qing", "101"), ("Lin Qing", "204")]
        import_rows(db, "Book A", "A", rows)
        assert names(db, "Book A") == [("Lin Qing", "101"), ("Lin Qing", "204")]
        undo(db, "Book A", "A")
        assert names(db, "Book A") == [("Lin Qing", "101"), ("Lin Qing", "204")]
        assert names(db, "Book B") == [("Shen An", "501"), ("Shen An", "503")]
        print("Chapter 12. Three contacts after retry. Undo preserved Lin Qing at 101 and 204. Zhou He was not added back.")


def main():
    if not __debug__:
        raise RuntimeError("Enable Python assertions to run this exercise.")
    with TemporaryDirectory() as temp:
        root = Path(temp)
        reminders()
        restore(root)
        address_book(root)


if __name__ == "__main__":
    main()
