"""Supplementary example: idempotently update one sensor status row."""
from pathlib import Path
import sqlite3

DATABASE = Path(__file__).with_name("edge.db")
STATUS_UPSERT = """
INSERT INTO sensor_status(sensor_id, status, updated_at)
VALUES (?, ?, ?)
ON CONFLICT(sensor_id) DO UPDATE SET
    status = excluded.status,
    updated_at = excluded.updated_at
"""


def main() -> None:
    if not DATABASE.exists():
        raise SystemExit("edge.db is missing; run the Module 4 setup first.")

    with sqlite3.connect(DATABASE) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS sensor_status (
                sensor_id INTEGER PRIMARY KEY,
                status TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
        """)
        connection.execute(
            STATUS_UPSERT,
            (1, "normal", "2026-12-01 10:00:00"),
        )
        connection.execute(
            STATUS_UPSERT,
            (1, "warning", "2026-12-01 10:05:00"),
        )
        result = connection.execute(
            "SELECT sensor_id, status, updated_at FROM sensor_status WHERE sensor_id = 1"
        ).fetchone()

    print("Final status row after two UPSERT operations:")
    print(result)


if __name__ == "__main__":
    main()
