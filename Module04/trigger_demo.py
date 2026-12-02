"""Inspect trigger definitions installed in the Module 4 edge database.

The actual trigger behaviour is exercised by test_triggers.py. This helper
only reads sqlite_master and does not create a second, competing schema.
"""
from pathlib import Path
import sqlite3

DATABASE = Path(__file__).with_name("edge.db")


def main() -> None:
    if not DATABASE.exists():
        raise SystemExit("edge.db is missing; run Module04/setup_db.py first.")

    with sqlite3.connect(DATABASE) as connection:
        definitions = connection.execute("""
            SELECT name, tbl_name, sql
            FROM sqlite_master
            WHERE type = 'trigger'
            ORDER BY name
        """).fetchall()

    if not definitions:
        print("No triggers are installed. Run Module04/apply_triggers.py.")
        return

    for name, table, sql in definitions:
        print(f"Trigger: {name}")
        print(f"Table: {table}")
        print(sql)
        print()


if __name__ == "__main__":
    main()
