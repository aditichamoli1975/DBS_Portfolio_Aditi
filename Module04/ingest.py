import sqlite3
import csv
from pathlib import Path

DB_PATH = Path(__file__).parent / "edge.db"
CSV_PATH = Path(__file__).parent / "readings.csv"

UPSERT_SQL = """
INSERT INTO reading (sensor_id, ts, value, interval_s)
VALUES (?, ?, ?, ?)
ON CONFLICT(sensor_id, ts)
DO UPDATE SET value = excluded.value;
"""

def ingest():
    db = sqlite3.connect(DB_PATH)
    db.execute("PRAGMA foreign_keys = ON")

    db.execute("""
        CREATE UNIQUE INDEX IF NOT EXISTS
        ux_reading_sensor_ts
        ON reading(sensor_id, ts)
    """)

    with open(CSV_PATH, newline="", encoding="utf-8") as file:
        rows = [
            (int(row["sensor_id"]), row["ts"],
             float(row["value"]), int(row["interval_s"]))
            for row in csv.DictReader(file)
        ]

    db.executemany(UPSERT_SQL, rows)
    db.commit()

    count = db.execute(
        "SELECT COUNT(*) FROM reading"
    ).fetchone()[0]

    print("Rows processed:", len(rows))
    print("Total reading rows:", count)

    db.close()


if __name__ == "__main__":
    ingest()