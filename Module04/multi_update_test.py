"""Check that one multi-row status UPDATE creates one audit row per change.

Run setup_status_audit.py before this supplementary exercise.
"""
from pathlib import Path
import sqlite3

DATABASE = Path(__file__).with_name("edge.db")
NEW_STATUS = "offline"
CHANGE_TIME = "2026-12-01 09:30:00"
NEW_SENSOR_ROWS = (
    (3, "normal", "2026-12-01"),
    (4, "normal", "2026-12-01"),
)


def main() -> None:
    if not DATABASE.exists():
        raise SystemExit("edge.db is missing; prepare the Module 4 database first.")

    with sqlite3.connect(DATABASE) as connection:
        connection.executemany(
            """
            INSERT OR IGNORE INTO sensor_status(sensor_id, status, updated_at)
            VALUES (?, ?, ?)
            """,
            NEW_SENSOR_ROWS,
        )
        before = connection.execute(
            "SELECT COUNT(*) FROM sensor_status_audit"
        ).fetchone()[0]

        connection.execute(
            """
            UPDATE sensor_status
            SET status = ?, updated_at = ?
            WHERE sensor_id IN (2, 3, 4)
              AND status <> ?
            """,
            (NEW_STATUS, CHANGE_TIME, NEW_STATUS),
        )
        after = connection.execute(
            "SELECT COUNT(*) FROM sensor_status_audit"
        ).fetchone()[0]
        changes = connection.execute(
            """
            SELECT sensor_id, old_status, new_status
            FROM sensor_status_audit
            ORDER BY audit_id
            """
        ).fetchall()

    created = after - before
    print(f"Audit rows added by the multi-row UPDATE: {created}")
    print(f"Recorded status transitions: {changes}")
    if created != 3:
        raise AssertionError(f"Expected three changed rows; observed {created}.")


if __name__ == "__main__":
    main()
