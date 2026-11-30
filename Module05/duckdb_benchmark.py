"""Compare normalized and denormalized queries in DuckDB.

The SQLite tables are exported through CSV first. This deliberately avoids
relying on DuckDB's downloadable SQLite extension.

Run from repository root after setup.py and normalize.py:
    uv run python Module05/duckdb_benchmark.py
"""
from __future__ import annotations

import csv
import sqlite3
import statistics
import tempfile
import time
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parents[1]
SQLITE_PATH = ROOT / "Module05" / "normalize.db"
OUTPUT_PATH = ROOT / "Module05" / "task5-duckdb-results.txt"
TABLES = ("machine", "part", "job", "job_part")
REPEATS = 7

NORMALIZED_QUERY = """
SELECT m.machine_id, m.site, j.technician,
       SUM(p.part_price) AS cost
FROM job AS j
JOIN machine AS m ON j.machine_id = m.machine_id
JOIN job_part AS jp ON j.job_id = jp.job_id
JOIN part AS p ON jp.part_no = p.part_no
WHERE CAST(j.done_on AS DATE) >= DATE '2026-03-01'
GROUP BY m.machine_id, m.site, j.technician
ORDER BY m.machine_id, j.technician
"""

DENORMALIZED_QUERY = """
SELECT machine_id, site, technician,
       SUM(part_price) AS cost
FROM report_jobpart
WHERE CAST(done_on AS DATE) >= DATE '2026-03-01'
GROUP BY machine_id, site, technician
ORDER BY machine_id, technician
"""


def export_sqlite_tables(csv_dir: Path) -> None:
    if not SQLITE_PATH.exists():
        raise SystemExit(
            "SQLite dataset missing. Run Module05/setup.py and Module05/normalize.py first."
        )

    with sqlite3.connect(SQLITE_PATH) as source:
        for table in TABLES:
            cursor = source.execute(f"SELECT * FROM {table}")
            target = csv_dir / f"{table}.csv"
            with target.open("w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow([column[0] for column in cursor.description])
                writer.writerows(cursor.fetchall())


def load_csv_tables(connection: duckdb.DuckDBPyConnection, csv_dir: Path) -> None:
    for table in TABLES:
        csv_path = (csv_dir / f"{table}.csv").as_posix().replace("'", "''")
        connection.execute(
            f"CREATE TABLE {table} AS SELECT * FROM read_csv_auto('{csv_path}', header=true)"
        )

    connection.execute("""
        CREATE TABLE report_jobpart AS
        SELECT j.job_id, m.machine_id, m.site, j.technician,
               jp.part_no, p.part_price, j.done_on
        FROM job AS j
        JOIN machine AS m ON j.machine_id = m.machine_id
        JOIN job_part AS jp ON j.job_id = jp.job_id
        JOIN part AS p ON jp.part_no = p.part_no
    """)


def timed_query(connection: duckdb.DuckDBPyConnection, query: str) -> tuple[float, list[tuple]]:
    started = time.perf_counter()
    rows = connection.execute(query).fetchall()
    return (time.perf_counter() - started) * 1000, rows


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="dbs-module05-") as temp:
        csv_dir = Path(temp)
        export_sqlite_tables(csv_dir)

        connection = duckdb.connect(":memory:")
        try:
            load_csv_tables(connection, csv_dir)

            report_rows = connection.execute(
                "SELECT COUNT(*) FROM report_jobpart"
            ).fetchone()[0]

            normalized_times: list[float] = []
            denormalized_times: list[float] = []
            normalized_result = None
            denormalized_result = None

            # Alternate query order to reduce a fixed warm-cache/order bias.
            for run_number in range(REPEATS):
                if run_number % 2 == 0:
                    n_ms, n_rows = timed_query(connection, NORMALIZED_QUERY)
                    d_ms, d_rows = timed_query(connection, DENORMALIZED_QUERY)
                else:
                    d_ms, d_rows = timed_query(connection, DENORMALIZED_QUERY)
                    n_ms, n_rows = timed_query(connection, NORMALIZED_QUERY)

                normalized_times.append(n_ms)
                denormalized_times.append(d_ms)
                normalized_result = n_rows
                denormalized_result = d_rows

            if normalized_result != denormalized_result:
                raise AssertionError("Normalized and denormalized results differ")

            normalized_median = statistics.median(normalized_times)
            denormalized_median = statistics.median(denormalized_times)
            speedup = (
                normalized_median / denormalized_median
                if denormalized_median
                else float("inf")
            )

            lines = [
                f"Report rows: {report_rows}",
                f"Runs per query: {REPEATS} (alternating order)",
                f"Normalized query median: {normalized_median:.3f} ms",
                f"Denormalized query median: {denormalized_median:.3f} ms",
                f"Denormalized speed ratio: {speedup:.2f}x",
                "Result equivalence: PASS",
                "Source transfer: SQLite tables exported to temporary CSV files",
            ]
            output = "\n".join(lines) + "\n"
            print(output, end="")
            OUTPUT_PATH.write_text(output, encoding="utf-8")
            print(f"Saved local results to {OUTPUT_PATH.relative_to(ROOT)}")
        finally:
            connection.close()


if __name__ == "__main__":
    main()
