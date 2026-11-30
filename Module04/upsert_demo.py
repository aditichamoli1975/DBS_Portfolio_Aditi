import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("edge.db")

with sqlite3.connect(DB_PATH) as db:
    db.execute("""
        CREATE TABLE IF NOT EXISTS sensor_status (
            sensor_id INTEGER PRIMARY KEY,
            status TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
    """)

    db.execute("""
        INSERT INTO sensor_status (sensor_id, status, updated_at)
        VALUES (?, ?, ?)
        ON CONFLICT(sensor_id)
        DO UPDATE SET
            status = excluded.status,
            updated_at = excluded.updated_at
    """, (1, "normal", "2026-11-11 10:00:00"))

    print("Current records:")
    for row in db.execute("SELECT * FROM sensor_status"):
        print(row)