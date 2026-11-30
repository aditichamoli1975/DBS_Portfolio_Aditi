"""Prepare the Module 4 edge database for ingestion and trigger tests.

Run from repository root:
    uv run python Module04/setup_db.py
"""
from pathlib import Path
import sqlite3

HERE = Path(__file__).resolve().parent
DB_PATH = HERE / "edge.db"
SCHEMA_PATH = HERE / "setup.sql"


def main() -> None:
    if DB_PATH.exists():
        DB_PATH.unlink()

    schema = SCHEMA_PATH.read_text(encoding="utf-8-sig")
    with sqlite3.connect(DB_PATH) as connection:
        connection.executescript(schema)
        connection.executemany(
            "INSERT INTO sensor(sensor_id, machine_id, metric, unit) VALUES (?, ?, ?, ?)",
            [
                (1, "cnc-01", "temp_c", "C"),
                (2, "cnc-01", "vib_rms", "mm/s"),
            ],
        )
        connection.commit()
        print("Created sensors:")
        for row in connection.execute(
            "SELECT sensor_id, machine_id, metric, unit FROM sensor ORDER BY sensor_id"
        ):
            print(row)
    print(f"Prepared {DB_PATH.name}; next run Module04/ingest.py")


if __name__ == "__main__":
    main()
