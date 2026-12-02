"""Build the normalized tables from the flat Module 5 fixture.

The decomposition itself is kept in task2-normalize.sql so the SQL can be
inspected and run independently of this Python helper.
"""
from pathlib import Path
import sqlite3

MODULE_DIR = Path(__file__).resolve().parent
DATABASE = MODULE_DIR / "normalize.db"
SQL_FILE = MODULE_DIR / "task2-normalize.sql"
TABLES = ("machine", "part", "job", "job_part")


def main() -> None:
    if not DATABASE.exists():
        raise SystemExit("Missing normalize.db; run Module05/setup.py first.")

    script = SQL_FILE.read_text(encoding="utf-8-sig")
    with sqlite3.connect(DATABASE) as connection:
        connection.execute("PRAGMA foreign_keys = ON")
        connection.executescript(script)

        for table in TABLES:
            amount = connection.execute(
                f"SELECT COUNT(*) FROM {table}"
            ).fetchone()[0]
            print(f"{table}: {amount} rows")

        violations = connection.execute("PRAGMA foreign_key_check").fetchall()
        print(f"Foreign-key violations: {len(violations)}")
        if violations:
            raise RuntimeError(f"Normalization produced foreign-key violations: {violations}")


if __name__ == "__main__":
    main()
