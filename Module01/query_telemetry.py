"""Run a parameterized query against the generated campus telemetry database.

Run from the repository root:
    uv run python Module01/query_telemetry.py BLD_A_R101_TEMP
"""
from __future__ import annotations

import argparse
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("campus_telemetry.db")

QUERY = """
SELECT recorded_at, value, unit
FROM sensor_readings
WHERE sensor_id = ?
  AND metric = ?
  AND recorded_at >= ?
  AND value >= ?
ORDER BY recorded_at
LIMIT ?
"""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sensor_id", nargs="?", default="BLD_A_R101_TEMP")
    parser.add_argument("--metric", default="temperature")
    parser.add_argument("--from-ts", dest="from_ts", default="2026-01-01 00:00:00")
    parser.add_argument("--minimum", type=float, default=20.0)
    parser.add_argument("--limit", type=int, default=10)
    args = parser.parse_args()

    if args.limit < 1:
        parser.error("--limit must be at least 1")

    if not DB_PATH.exists():
        raise SystemExit(
            "Database not found. Run: uv run python Module01/telemetry_gen.py"
        )

    parameters = (
        args.sensor_id,
        args.metric,
        args.from_ts,
        args.minimum,
        args.limit,
    )

    with sqlite3.connect(DB_PATH) as connection:
        print("Bound parameters:", parameters)
        print("\nQuery plan:")
        for row in connection.execute("EXPLAIN QUERY PLAN " + QUERY, parameters):
            print(row)

        print("\nQuery results:")
        rows = connection.execute(QUERY, parameters).fetchall()
        for recorded_at, value, unit in rows:
            print(f"{recorded_at} | {value:.2f} {unit}")
        print(f"Rows returned: {len(rows)}")


if __name__ == "__main__":
    main()
