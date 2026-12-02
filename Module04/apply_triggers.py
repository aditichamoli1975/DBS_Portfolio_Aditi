"""Install the alarm and audit triggers into the prepared edge database."""
from pathlib import Path
import sqlite3

MODULE_DIR = Path(__file__).resolve().parent
DATABASE = MODULE_DIR / "edge.db"
TRIGGER_SQL = MODULE_DIR / "task3-triggers.sql"


def main() -> None:
    if not DATABASE.exists():
        raise SystemExit("edge.db is missing; run Module04/setup_db.py first.")

    script = TRIGGER_SQL.read_text(encoding="utf-8-sig")
    with sqlite3.connect(DATABASE) as connection:
        connection.execute("PRAGMA foreign_keys = ON")
        connection.executescript(script)
        installed = connection.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'trigger'
            ORDER BY name
        """).fetchall()

    print("Installed trigger definitions:")
    for (name,) in installed:
        print(f"- {name}")


if __name__ == "__main__":
    main()
