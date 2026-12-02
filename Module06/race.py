# Follows the official Module 6a analytical-race task; this implementation also checks result equivalence.
# Course source: https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/06a-duckdb-analytical-engine.md
"""Interleaved SQLite vs DuckDB/Parquet analytical benchmark.

Run after Module06/prepare.py and Module06/to_parquet.py.
"""
import sqlite3
import statistics
import time
from pathlib import Path

import duckdb

RUNS = 5
HERE = Path(__file__).resolve().parent
SQLITE_DB = HERE / "history.db"
PARQUET_FILE = HERE / "report_history.parquet"

if not SQLITE_DB.exists() or not PARQUET_FILE.exists():
    raise SystemExit("Run Module06/prepare.py and Module06/to_parquet.py first.")

sqlite_connection = sqlite3.connect(SQLITE_DB)
duck_connection = duckdb.connect()
parquet_sql = PARQUET_FILE.as_posix().replace("'", "''")

dashboard_sqlite = """
SELECT machine_id, site, technician, SUM(part_price) AS cost
FROM report_history
WHERE done_on >= '2026-01-01'
GROUP BY machine_id, site, technician
ORDER BY machine_id, site, technician
"""

dashboard_duckdb = f"""
SELECT machine_id, site, technician, SUM(part_price) AS cost
FROM read_parquet('{parquet_sql}')
WHERE done_on >= DATE '2026-01-01'
GROUP BY machine_id, site, technician
ORDER BY machine_id, site, technician
"""

monthly_sqlite = """
SELECT strftime('%Y-%m', done_on) AS month,
       machine_id, COUNT(*) AS jobs, SUM(part_price) AS cost
FROM report_history
GROUP BY month, machine_id
ORDER BY month, machine_id
"""

monthly_duckdb = f"""
SELECT strftime(done_on, '%Y-%m') AS month,
       machine_id, COUNT(*) AS jobs, SUM(part_price) AS cost
FROM read_parquet('{parquet_sql}')
GROUP BY month, machine_id
ORDER BY month, machine_id
"""


def run_timed(connection, query):
    started = time.perf_counter()
    rows = connection.execute(query).fetchall()
    return (time.perf_counter() - started) * 1000, rows


def spread(values):
    return f"{min(values):.1f}-{max(values):.1f}"


def benchmark(label, sqlite_query, duck_query):
    # Warm up both engines and verify the same logical result.
    _, sqlite_result = run_timed(sqlite_connection, sqlite_query)
    _, duck_result = run_timed(duck_connection, duck_query)
    if sqlite_result != duck_result:
        raise AssertionError(f"{label}: SQLite and DuckDB results differ")

    sqlite_times = []
    duck_times = []
    for run_number in range(RUNS):
        if run_number % 2 == 0:
            sqlite_ms, sqlite_rows = run_timed(sqlite_connection, sqlite_query)
            duck_ms, duck_rows = run_timed(duck_connection, duck_query)
        else:
            duck_ms, duck_rows = run_timed(duck_connection, duck_query)
            sqlite_ms, sqlite_rows = run_timed(sqlite_connection, sqlite_query)

        if sqlite_rows != duck_rows:
            raise AssertionError(f"{label}: result mismatch on run {run_number + 1}")
        sqlite_times.append(sqlite_ms)
        duck_times.append(duck_ms)

    sqlite_median = statistics.median(sqlite_times)
    duck_median = statistics.median(duck_times)
    ratio = sqlite_median / duck_median if duck_median else float("inf")

    print(
        f"{label:10s} "
        f"SQLite median {sqlite_median:8.1f} ms [{spread(sqlite_times)}] | "
        f"DuckDB median {duck_median:8.1f} ms [{spread(duck_times)}] | "
        f"{ratio:6.1f}x | equivalent results: PASS"
    )


try:
    print(f"Dataset: {PARQUET_FILE.name}")
    print(f"Runs per engine/query: {RUNS}; order alternates; statistic: median")
    benchmark("dashboard", dashboard_sqlite, dashboard_duckdb)
    benchmark("monthly", monthly_sqlite, monthly_duckdb)
finally:
    sqlite_connection.close()
    duck_connection.close()
