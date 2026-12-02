"""Demonstrate SQLite's single-writer coordination with two local connections.

This is a local SQLite illustration of the two-writer idea in Module 6b.
It is not a PostgreSQL test and does not reproduce a remote server or pod.
Run from the repository root with:
    python Module06b/concurrency_sqlite.py
"""
from pathlib import Path
import sqlite3
import tempfile


def create_demo_database(path: Path) -> None:
    with sqlite3.connect(path) as connection:
        connection.execute(
            "CREATE TABLE record (record_id INTEGER PRIMARY KEY, note TEXT NOT NULL)"
        )
        connection.execute(
            "INSERT INTO record (record_id, note) VALUES (1, 'initial')"
        )


def show_writer_contention(path: Path) -> None:
    first = sqlite3.connect(path, timeout=0.1)
    second = sqlite3.connect(path, timeout=0.1)

    try:
        first.execute("BEGIN IMMEDIATE")
        first.execute(
            "UPDATE record SET note = ? WHERE record_id = 1",
            ("written by connection one",),
        )
        print("connection one: write transaction is open")

        try:
            second.execute("BEGIN IMMEDIATE")
            second.execute(
                "UPDATE record SET note = ? WHERE record_id = 1",
                ("written by connection two",),
            )
        except sqlite3.OperationalError as error:
            print(f"connection two: could not start competing write ({error})")
            second.rollback()
        else:
            second.commit()
            print("connection two: acquired the write transaction")

        first.commit()
        print("connection one: committed")

        with sqlite3.connect(path) as check:
            final_note = check.execute(
                "SELECT note FROM record WHERE record_id = 1"
            ).fetchone()[0]
        print(f"stored value after the transactions: {final_note}")
    finally:
        first.close()
        second.close()


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="module06b-") as folder:
        database_path = Path(folder) / "writer-contention.sqlite"
        create_demo_database(database_path)
        show_writer_contention(database_path)


if __name__ == "__main__":
    main()
