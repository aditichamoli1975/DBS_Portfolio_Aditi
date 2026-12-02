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


def quoted_path(path: Path) -> str:
    return path.as_posix().replace("'", "''")


def main() -> None:
    for required in (PARQUET_FILE, SQLITE_FILE):
        if not required.exists():
            raise SystemExit(f"Required file is missing: {required}")

    analytical_query = DUCKDB_QUERY.format(parquet=quoted_path(PARQUET_FILE))
    with duckdb.connect(":memory:") as analytical:
        print("DuckDB EXPLAIN ANALYZE (executes the analytical query):")
        plan = analytical.execute(
            "EXPLAIN ANALYZE " + analytical_query
        ).fetchone()[1]
        print(plan)

    with sqlite3.connect(SQLITE_FILE) as operational:
        print("\nSQLite EXPLAIN QUERY PLAN (describes the access strategy):")
        for row in operational.execute(
            "EXPLAIN QUERY PLAN " + SQLITE_QUERY
        ):
            print(row)


if __name__ == "__main__":
    main()
