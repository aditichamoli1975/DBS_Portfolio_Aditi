"""Create the deterministic Module 3 warehouse database.

Run from repository root:
    uv run python Module03/setup_db.py
"""
from pathlib import Path
import sqlite3

HERE = Path(__file__).resolve().parent
SQL_PATH = HERE / "setup.sql"
DB_PATH = HERE / "warehouse.db"


def main() -> None:
    if DB_PATH.exists():
        DB_PATH.unlink()
    sql = SQL_PATH.read_text(encoding="utf-8-sig")
    with sqlite3.connect(DB_PATH) as connection:
        connection.executescript(sql)
        for table in ("customer", "product", "orders", "order_line"):
            count = connection.execute(
                f"SELECT COUNT(*) FROM {table}"
            ).fetchone()[0]
            print(f"{table}: {count:,} rows")
    print(f"Created {DB_PATH.name}")


if __name__ == "__main__":
    main()
