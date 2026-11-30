"""Smoke tests for the Module 1 local-first workflow.

Run from the repository root with:
    uv run python tests/smoke_module01.py
"""
from __future__ import annotations

import sqlite3
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(*args: str) -> str:
    result = subprocess.run(
        [sys.executable, *args],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout


def main() -> None:
    run("Module01/first_database.py")
    run("Module01/telemetry_gen.py")

    database = ROOT / "Module01" / "campus_telemetry.db"
    assert database.exists(), "telemetry database was not created"

    with sqlite3.connect(database) as connection:
        count = connection.execute(
            "SELECT COUNT(*) FROM sensor_readings"
        ).fetchone()[0]
        sensors = connection.execute(
            "SELECT COUNT(DISTINCT sensor_id) FROM sensor_readings"
        ).fetchone()[0]
        buildings = connection.execute(
            "SELECT COUNT(DISTINCT building) FROM sensor_readings"
        ).fetchone()[0]
        index_names = {
            row[0]
            for row in connection.execute(
                "SELECT name FROM sqlite_master WHERE type = 'index'"
            )
        }

    assert count == 50_000, f"expected 50,000 rows, got {count}"
    assert sensors == 10, f"expected 10 sensors, got {sensors}"
    assert buildings == 5, f"expected 5 buildings, got {buildings}"
    assert "idx_readings_sensor_time" in index_names, "composite index missing"

    quality = run("Module01/quality_audit.py")
    assert "Quality checks: PASS" in quality
    assert "Excess rows in duplicate sensor/timestamp keys: 0" in quality

    normal = run("Module01/query_telemetry.py", "BLD_A_R101_TEMP")
    assert "Query plan:" in normal
    assert "Rows returned:" in normal

    injection = run("Module01/query_telemetry.py", "' OR 1=1 --")
    assert "Rows returned: 0" in injection, "bound parameter was not treated as data"

    print("Module 1 smoke tests: PASS")
    print(f"Telemetry rows: {count}")
    print(f"Distinct sensors: {sensors}")
    print(f"Buildings: {buildings}")
    print("Parameterized input test: PASS")
    print("Telemetry quality audit: PASS")


if __name__ == "__main__":
    main()
