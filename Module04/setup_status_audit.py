"""Create an isolated fixture for the multi-row status audit exercise.

This fixture is separate from the sensor-reading alarm/audit tables. It makes
multi_update_test.py reproducible without relying on an undocumented database
left over from another task.
Run from the repository root:
    uv run python Module04/setup_status_audit.py
"""
from pathlib import Path
import sqlite3

DB_PATH = Path(__file__).resolve().with_name("edge.db")


def main() -> None:
    with sqlite3.connect(DB_PATH) as connection:
        connection.executescript(
            """
            DROP TRIGGER IF EXISTS trg_sensor_status_audit;
            DROP TABLE IF EXISTS sensor_status_audit;
            DROP TABLE IF EXISTS sensor_status;

            CREATE TABLE sensor_status (
                sensor_id INTEGER PRIMARY KEY,
                status TEXT NOT NULL
                    CHECK (status IN ('normal', 'offline', 'warning')),
                updated_at TEXT NOT NULL
            );

            CREATE TABLE sensor_status_audit (
                audit_id INTEGER PRIMARY KEY AUTOINCREMENT,
                sensor_id INTEGER NOT NULL,
                old_status TEXT NOT NULL,
                new_status TEXT NOT NULL,
                changed_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TRIGGER trg_sensor_status_audit
            AFTER UPDATE OF status ON sensor_status
            FOR EACH ROW
            WHEN OLD.status <> NEW.status
            BEGIN
                INSERT INTO sensor_status_audit (
                    sensor_id, old_status, new_status
                )
                VALUES (
                    OLD.sensor_id, OLD.status, NEW.status
                );
            END;
            """
        )
        connection.executemany(
            """
            INSERT INTO sensor_status(sensor_id, status, updated_at)
            VALUES (?, ?, ?)
            """,
            [
                (1, "normal", "2026-11-11"),
                (2, "normal", "2026-11-11"),
            ],
        )
        count = connection.execute(
            "SELECT COUNT(*) FROM sensor_status"
        ).fetchone()[0]
        print(f"Prepared sensor_status fixture: {count} initial rows")
        print("Prepared update audit trigger: trg_sensor_status_audit")


if __name__ == "__main__":
    main()
