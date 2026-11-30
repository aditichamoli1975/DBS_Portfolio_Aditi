"""Check the generated campus readings against the Module 1 data rules.

Run from the repository root:
    uv run python Module01/telemetry_gen.py
    uv run python Module01/quality_audit.py

The source data is synthetic. This report checks the exercise database only.
"""
from __future__ import annotations

import sqlite3
from dataclasses import dataclass
from pathlib import Path

DB_PATH = Path(__file__).with_name("campus_telemetry.db")

# These limits are exercise assumptions, not clinical or building-safety limits.
METRIC_RULES = {
    "temperature": ("C", -10, 50),
    "humidity": ("%", 0, 100),
    "co2": ("ppm", 250, 5_000),
}


@dataclass(frozen=True)
class AuditResult:
    rows: int
    missing_required: int
    unknown_metrics: int
    unit_mismatches: int
    out_of_range: int
    duplicate_rows: int
    profile: list[tuple[str, str, int, float, float, float]]

    @property
    def passed(self) -> bool:
        return self.rows > 0 and not any(
            (
                self.missing_required,
                self.unknown_metrics,
                self.unit_mismatches,
                self.out_of_range,
                self.duplicate_rows,
            )
        )


def count(connection: sqlite3.Connection, query: str) -> int:
    """Return the first integer from a single-value audit query."""
    row = connection.execute(query).fetchone()
    return int(row[0])


def audit(connection: sqlite3.Connection) -> AuditResult:
    """Run independent checks so each rule can be inspected and tested."""
    rows = count(connection, "SELECT COUNT(*) FROM sensor_readings")

    missing_required = count(
        connection,
        """
        SELECT COUNT(*)
        FROM sensor_readings
        WHERE sensor_id IS NULL OR TRIM(sensor_id) = ''
           OR building IS NULL OR TRIM(building) = ''
           OR room IS NULL OR TRIM(room) = ''
           OR metric IS NULL OR value IS NULL OR unit IS NULL
           OR recorded_at IS NULL
           OR strftime('%s', recorded_at) IS NULL
        """,
    )
    known_metrics = ", ".join(f"'{metric}'" for metric in METRIC_RULES)
    unknown_metrics = count(
        connection,
        f"""
        SELECT COUNT(*) FROM sensor_readings
        WHERE metric NOT IN ({known_metrics}) OR metric IS NULL
        """,
    )
    unit_mismatches = count(
        connection,
        """
        SELECT COUNT(*)
        FROM sensor_readings
        WHERE (metric = 'temperature' AND unit <> 'C')
           OR (metric = 'humidity' AND unit <> '%')
           OR (metric = 'co2' AND unit <> 'ppm')
        """,
    )
    out_of_range = count(
        connection,
        """
        SELECT COUNT(*)
        FROM sensor_readings
        WHERE (metric = 'temperature' AND value NOT BETWEEN -10 AND 50)
           OR (metric = 'humidity' AND value NOT BETWEEN 0 AND 100)
           OR (metric = 'co2' AND value NOT BETWEEN 250 AND 5000)
        """,
    )
    # Count excess rows, not just the number of duplicate groups.
    duplicate_rows = count(
        connection,
        """
        SELECT COALESCE(SUM(group_size - 1), 0)
        FROM (
            SELECT COUNT(*) AS group_size
            FROM sensor_readings
            GROUP BY sensor_id, recorded_at
            HAVING COUNT(*) > 1
        )
        """,
    )
    profile = connection.execute(
        """
        SELECT metric, unit, COUNT(*), ROUND(AVG(value), 2),
               ROUND(MIN(value), 2), ROUND(MAX(value), 2)
        FROM sensor_readings
        GROUP BY metric, unit
        ORDER BY metric, unit
        """
    ).fetchall()

    return AuditResult(
        rows=rows,
        missing_required=missing_required,
        unknown_metrics=unknown_metrics,
        unit_mismatches=unit_mismatches,
        out_of_range=out_of_range,
        duplicate_rows=duplicate_rows,
        profile=profile,
    )


def main() -> None:
    if not DB_PATH.exists():
        raise SystemExit(
            "Database not found. Run: uv run python Module01/telemetry_gen.py"
        )

    with sqlite3.connect(DB_PATH) as connection:
        result = audit(connection)

    print(f"Database: {DB_PATH.name}")
    print(f"Rows checked: {result.rows:,}")
    print(f"Rows with missing required fields: {result.missing_required}")
    print(f"Rows with an unknown metric: {result.unknown_metrics}")
    print(f"Rows with a metric/unit mismatch: {result.unit_mismatches}")
    print(f"Rows outside configured exercise ranges: {result.out_of_range}")
    print(f"Excess rows in duplicate sensor/timestamp keys: {result.duplicate_rows}")
    print("\nMetric profile:")
    for metric, unit, rows, average, minimum, maximum in result.profile:
        print(
            f"{metric}: {rows:,} rows | average {average} {unit} "
            f"| range {minimum}–{maximum} {unit}"
        )

    print(f"Quality checks: {'PASS' if result.passed else 'FAIL'}")
    if not result.passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
