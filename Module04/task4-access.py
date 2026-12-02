"""Show view-based reporting through a read-only SQLite connection.

SQLite has no server-style GRANT/REVOKE users. This demonstrates a narrower
file/connection boundary and must not be described as role-based authorization.
"""
from pathlib import Path
import sqlite3

DATABASE = Path(__file__).with_name("edge.db")


def main() -> None:
    if not DATABASE.exists():
        raise SystemExit("edge.db is missing; run Module04/setup_db.py first.")

    with sqlite3.connect(DATABASE) as writable:
        writable.execute("PRAGMA foreign_keys = ON")
        writable.execute("DROP VIEW IF EXISTS machine_health")
        writable.execute("""
            CREATE VIEW machine_health AS
            SELECT
                sensor.machine_id,
                sensor.metric,
                MAX(reading.value) AS peak_value,
                COUNT(reading.reading_id) AS reading_count
            FROM sensor
            LEFT JOIN reading USING (sensor_id)
            GROUP BY sensor.machine_id, sensor.metric
        """)

    read_only_uri = DATABASE.resolve().as_uri() + "?mode=ro"
    with sqlite3.connect(read_only_uri, uri=True) as reader:
        count = reader.execute(
            "SELECT COUNT(*) FROM reading"
        ).fetchone()[0]
        health = reader.execute(
            "SELECT * FROM machine_health ORDER BY machine_id, metric"
        ).fetchall()
        print(f"Reading count visible to read-only connection: {count}")
        print("Aggregated view:")
        for row in health:
            print(row)

        try:
            reader.execute("DELETE FROM reading WHERE 1 = 0")
        except sqlite3.OperationalError as error:
            print(f"Write rejected as expected: {error}")
        else:
            raise AssertionError("A write unexpectedly succeeded on the read-only connection.")


if __name__ == "__main__":
    main()
