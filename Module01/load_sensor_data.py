import csv
import sqlite3
from pathlib import Path

folder = Path(__file__).parent
csv_path = folder / "sensor_readings.csv"
db_path = folder / "weather.db"

if not csv_path.exists():
    raise FileNotFoundError(f"Sample CSV not found: {csv_path}")

with csv_path.open(encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    required = {"timestamp", "device_id", "temperature_c", "humidity_pct"}
    if not reader.fieldnames or not required.issubset(reader.fieldnames):
        raise ValueError(f"CSV must contain columns: {sorted(required)}")
    rows = [
        (
            row["timestamp"],
            row["device_id"],
            float(row["temperature_c"]),
            int(row["humidity_pct"]),
        )
        for row in reader
    ]

with sqlite3.connect(db_path) as connection:
    connection.execute("""
        CREATE TABLE IF NOT EXISTS sensor_readings (
            id INTEGER PRIMARY KEY,
            timestamp TEXT NOT NULL,
            device_id TEXT NOT NULL,
            temperature_c REAL NOT NULL,
            humidity_pct INTEGER NOT NULL
        )
    """)
    # Replace the sample dataset so rerunning the loader is deterministic.
    connection.execute("DELETE FROM sensor_readings")
    connection.executemany("""
        INSERT INTO sensor_readings
        (timestamp, device_id, temperature_c, humidity_pct)
        VALUES (?, ?, ?, ?)
    """, rows)
    count = connection.execute(
        "SELECT COUNT(*) FROM sensor_readings"
    ).fetchone()[0]

print(f"Loaded {count} sensor readings from {csv_path.name} into {db_path.name}")
