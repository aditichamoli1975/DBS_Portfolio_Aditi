"""Run a portfolio-specific quality audit on the generated campus telemetry.

Run from the repository root:
    uv run python Module01/quality_audit.py

The audit checks data quality; it does not claim the synthetic readings are real.
"""
from __future__ import annotations

import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("campus_telemetry.db")


def main() -> None:
    if not DB_PATH.exists():
        raise SystemExit(
            "Database not found. Run: uv run python Module01/telemetry_gen.py"
        )

    with sqlite3.connect(DB_PATH) as connection:
        total = connection.execute(
            "SELECT COUNT(*) FROM sensor_readings"
        ).fetchone()[0]
        missing_fields = connection.execute(
            """
            SELECT COUNT(*)
            FROM sensor_readings
            WHERE sensor_id IS NULL OR TRIM(sensor_id) = ''
               OR building IS NULL OR TRIM(building) = ''
               OR room IS NULL OR TRIM(room) = ''
               OR metric IS NULL OR value IS NULL OR unit IS NULL
               OR recorded_at IS NULL OR strftime('%s', recorded_at) IS NULL
            """
        ).fetchone()[0]
        invalid_units = connection.execute(
            """
            SELECT COUNT(*)
            FROM sensor_readings
            WHERE (metric = 'temperature' AND unit <> 'C')
               OR (metric = 'humidity' AND unit <> '%')
               OR (metric = 'co2' AND unit <> 'ppm')
            """
        ).fetchone()[0]
        out_of_range = connection.execute(
            """
            SELECT COUNT(*)
            FROM sensor_readings
            WHERE (metric = 'temperature' AND value NOT BETWEEN -10 AND 50)
               OR (metric = 'humidity' AND value NOT BETWEEN 0 AND 100)
               OR (metric = 'co2' AND value NOT BETWEEN 250 AND 5000)
            """
        ).fetchone()[0]
        duplicate_keys = connection.execute(
            """
            SELECT COUNT(*)
            FROM (
                SELECT sensor_id, recorded_at
                FROM sensor_readings
                GROUP BY sensor_id, recorded_at
                HAVING COUNT(*) > 1
            )
            """
        ).fetchone()[0]
        summary = connection.execute(
            """
            SELECT metric, unit, COUNT(*), ROUND(AVG(value), 2),
                   ROUND(MIN(value), 2), ROUND(MAX(value), 2)
            FROM sensor_readings
            GROUP BY metric, unit
            ORDER BY metric
            """
        ).fetchall()

    print(f"Database: {DB_PATH.name}")
    print(f"Rows checked: {total:,}")
    print(f"Rows with missing or invalid required fields: {missing_fields}")
    print(f"Rows with a metric/unit mismatch: {invalid_units}")
    print(f"Rows outside the configured domain ranges: {out_of_range}")
    print(f"Duplicate sensor/timestamp groups: {duplicate_keys}")
    print("\nMetric profile:")
    for metric, unit, count, average, minimum, maximum in summary:
        print(
            f"{metric}: {count:,} rows | average {average} {unit} "
            f"| range {minimum}–{maximum} {unit}"
        )

    passed = total > 0 and not any(
        (missing_fields, invalid_units, out_of_range, duplicate_keys)
    )
    print(f"Quality checks: {'PASS' if passed else 'FAIL'}")
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
