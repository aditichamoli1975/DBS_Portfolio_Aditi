"""Load sensor readings using the replay-safe UPSERT required in Module 4.

Run setup_db.py first, then run this script twice to test idempotency.
The natural key and conflict action follow the official course exercise.
"""
from pathlib import Path
import csv
import sqlite3

MODULE_DIR = Path(__file__).resolve().parent
DATABASE = MODULE_DIR / "edge.db"
SOURCE_CSV = MODULE_DIR / "readings.csv"

UPSERT = """
INSERT INTO reading (sensor_id, ts, value, interval_s)
VALUES (?, ?, ?, ?)
ON CONFLICT(sensor_id, ts)
DO UPDATE SET value = excluded.value
"""


def load_rows():
    with SOURCE_CSV.open(newline="", encoding="utf-8-sig") as source:
        reader = csv.DictReader(source)
        expected = {"sensor_id", "ts", "value", "interval_s"}
        if not reader.fieldnames or not expected.issubset(reader.fieldnames):
            raise ValueError(f"CSV must contain these columns: {sorted(expected)}")

        return [
            (
                int(row["sensor_id"]),
                row["ts"].strip(),
                float(row["value"]),
                int(row["interval_s"]),
            )
            for row in reader
        ]


def main() -> None:
    if not DATABASE.exists():
        raise SystemExit("edge.db is missing; run Module04/setup_db.py first.")
    if not SOURCE_CSV.exists():
        raise SystemExit("readings.csv is missing.")

    rows = load_rows()
    with sqlite3.connect(DATABASE) as connection:
        connection.execute("PRAGMA foreign_keys = ON")
        connection.execute("""
            CREATE UNIQUE INDEX IF NOT EXISTS ux_reading_sensor_ts
            ON reading(sensor_id, ts)
        """)
        connection.executemany(UPSERT, rows)
        total = connection.execute(
            "SELECT COUNT(*) FROM reading"
        ).fetchone()[0]
        unique_keys = connection.execute(
            "SELECT COUNT(*) FROM (SELECT sensor_id, ts FROM reading GROUP BY sensor_id, ts)"
        ).fetchone()[0]

    print(f"CSV records processed: {len(rows)}")
    print(f"Reading rows stored: {total}")
    print(f"Distinct sensor/time keys: {unique_keys}")
    if total != unique_keys:
        raise RuntimeError("Duplicate sensor/time keys remain after ingestion.")


if __name__ == "__main__":
    main()
