"""Small reproducible SQLite writer-lock demonstration (local fallback for Task 1).

This is NOT the PostgreSQL pod/server experiment. It demonstrates SQLite's
single-writer behavior with two connections in one process.
Run: python Module06b/concurrency_sqlite.py
"""
import sqlite3
import tempfile
from pathlib import Path

db_path = Path(tempfile.gettempdir()) / "module06b_lock_demo.db"
if db_path.exists():
    db_path.unlink()

setup = sqlite3.connect(db_path)
setup.execute("CREATE TABLE item(id INTEGER PRIMARY KEY, value TEXT)")
setup.execute("INSERT INTO item VALUES (1, 'start')")
setup.commit()
setup.close()

writer1 = sqlite3.connect(db_path, timeout=0.2)
writer2 = sqlite3.connect(db_path, timeout=0.2)

try:
    writer1.execute("BEGIN IMMEDIATE")
    writer1.execute("UPDATE item SET value='writer-1' WHERE id=1")
    print("writer 1: acquired write lock and updated row (not committed yet)")

    try:
        writer2.execute("BEGIN IMMEDIATE")
        writer2.execute("UPDATE item SET value='writer-2' WHERE id=1")
        writer2.commit()
        print("writer 2: unexpectedly acquired lock")
    except sqlite3.OperationalError as exc:
        print(f"writer 2: blocked/rejected while writer 1 holds lock: {exc}")
        writer2.rollback()

    writer1.commit()
    print("writer 1: committed")

    check = sqlite3.connect(db_path)
    print("final row:", check.execute("SELECT * FROM item").fetchone())
    check.close()
finally:
    writer1.close()
    writer2.close()
    try:
        db_path.unlink()
    except FileNotFoundError:
        pass
