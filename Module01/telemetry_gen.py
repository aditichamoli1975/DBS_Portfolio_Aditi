"""Generate deterministic campus environmental telemetry for Module 1.

Run from the repository root:
    uv run python Module01/telemetry_gen.py

The generated SQLite database is local exercise output and is not committed.
"""
from __future__ import annotations

import random
import sqlite3
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB_PATH = ROOT / "campus_telemetry.db"
ROW_COUNT = 50_000
SEED = 2026
SENSORS = [
    ("BLD_A_R101_TEMP", "Building A", "Room 101", "temperature", "C"),
    ("BLD_A_R101_HUM", "Building A", "Room 101", "humidity", "%"),
    ("BLD_A_R202_TEMP", "Building A", "Room 202", "temperature", "C"),
    ("BLD_B_LAB1_TEMP", "Building B", "Lab 1", "temperature", "C"),
    ("BLD_B_LAB1_CO2", "Building B", "Lab 1", "co2", "ppm"),
    ("BLD_C_LIB_TEMP", "Building C", "Library", "temperature", "C"),
    ("BLD_C_LIB_HUM", "Building C", "Library", "humidity", "%"),
    ("BLD_D_HALL_CO2", "Building D", "Lecture Hall", "co2", "ppm"),
    ("BLD_D_HALL_TEMP", "Building D", "Lecture Hall", "temperature", "C"),
    ("BLD_E_OFFICE_TEMP", "Building E", "Office 12", "temperature", "C"),
]


def measurement(metric: str, rng: random.Random) -> float:
    ranges = {
        "temperature": (18.0, 27.0),
        "humidity": (30.0, 65.0),
        "co2": (420.0, 1400.0),
    }
    low, high = ranges[metric]
    return round(rng.uniform(low, high), 2)


def main() -> None:
    rng = random.Random(SEED)
    started = time.perf_counter()
    base_epoch = 1_767_225_600  # 2026-01-01 00:00:00 UTC

    with sqlite3.connect(DB_PATH) as connection:
        connection.execute("DROP TABLE IF EXISTS sensor_readings")
        connection.execute(
            """
            CREATE TABLE sensor_readings (
                reading_id INTEGER PRIMARY KEY,
                sensor_id TEXT NOT NULL,
                building TEXT NOT NULL,
                room TEXT NOT NULL,
                metric TEXT NOT NULL CHECK (metric IN ('temperature', 'humidity', 'co2')),
                value REAL NOT NULL,
                unit TEXT NOT NULL,
                recorded_at TEXT NOT NULL
            )
            """
        )
        rows = []
        for index in range(ROW_COUNT):
            sensor_id, building, room, metric, unit = SENSORS[index % len(SENSORS)]
            recorded_at = time.strftime(
                "%Y-%m-%d %H:%M:%S",
                time.gmtime(base_epoch + index * 60),
            )
            rows.append(
                (
                    sensor_id,
                    building,
                    room,
                    metric,
                    measurement(metric, rng),
                    unit,
                    recorded_at,
                )
            )

        connection.executemany(
            """
            INSERT INTO sensor_readings
                (sensor_id, building, room, metric, value, unit, recorded_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            rows,
        )
        connection.execute(
            "CREATE INDEX idx_readings_sensor_time "
            "ON sensor_readings(sensor_id, recorded_at)"
        )
        total = connection.execute(
            "SELECT COUNT(*) FROM sensor_readings"
        ).fetchone()[0]
        summaries = connection.execute(
            """
            SELECT building, metric, COUNT(*) AS readings,
                   ROUND(AVG(value), 2) AS average_value,
                   MIN(unit) AS unit
            FROM sensor_readings
            GROUP BY building, metric
            ORDER BY building, metric
            """
        ).fetchall()

    elapsed = time.perf_counter() - started
    print(f"Database: {DB_PATH.name}")
    print(f"Rows inserted: {total:,}")
    print(f"Buildings: {len({sensor[1] for sensor in SENSORS})}")
    print(f"Sensors: {len(SENSORS)}")
    print(f"Database size: {DB_PATH.stat().st_size / 1024:,.1f} KiB")
    print(f"Generation, insertion and indexing: {elapsed:.3f} seconds")
    print("\nSummary by building and metric:")
    for building, metric, count, average, unit in summaries:
        print(
            f"{building} | {metric}: {count:,} readings, "
            f"average {average:.2f} {unit}"
        )


if __name__ == "__main__":
    main()
