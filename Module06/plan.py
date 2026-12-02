# Plan inspection follows the official Module 6a query-plan task.
# Course source: https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/06a-duckdb-analytical-engine.md
"""Inspect the DuckDB Parquet plan and the equivalent SQLite access plan."""
from pathlib import Path
import sqlite3

import duckdb

MODULE_DIR = Path(__file__).resolve().parent
PARQUET_FILE = MODULE_DIR / "report_history.parquet"
SQLITE_FILE = MODULE_DIR / "history.db"

DUCKDB_QUERY = """
SELECT machine_id, site, technician, SUM(part_price) AS cost
FROM read_parquet('{parquet}')
WHERE done_on >= DATE '2026-01-01'
GROUP BY machine_id, site, technician
"""

SQLITE_QUERY = """
SELECT machine_id, site, technician, SUM(part_price) AS cost
FROM report_history
WHERE done_on >= '2026-01-01'
GROUP BY machine_id, site, technician
"""


def main() -> None:
    for required in (PARQUET_FILE, SQLITE_FILE):
        if not required.exists():
            raise SystemExit(f"Required file is missing: {required}")

    parquet_path = PARQUET_FILE.as_posix().replace("'", "''")
    analytical_query = DUCKDB_QUERY.format(parquet=parquet_path)

    analytical = duckdb.connect(":memory:")
    try:
        print("DuckDB EXPLAIN ANALYZE (executes the analytical query):")
        plan = analytical.execute(
            "EXPLAIN ANALYZE " + analytical_query
        ).fetchone()[1]
        print(plan)
    finally:
        analytical.close()

    operational = sqlite3.connect(SQLITE_FILE)
    try:
        print("\nSQLite EXPLAIN QUERY PLAN (describes the access strategy):")
        for row in operational.execute(
            "EXPLAIN QUERY PLAN " + SQLITE_QUERY
        ):
            print(row)
    finally:
        operational.close()


if __name__ == "__main__":
    main()
