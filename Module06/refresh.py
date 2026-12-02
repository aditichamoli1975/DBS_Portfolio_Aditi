"""Refresh the Parquet reporting copy from SQLite and optionally verify it.

# Optional refresh exercise specified by the official Module 6a instructions.
# Course source: https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/06a-duckdb-analytical-engine.md

Run from the repository root:
    uv run python Module06/refresh.py --check

The check compares row count and rounded SUM(part_price). This aggregate is a
useful consistency check, not a cryptographic checksum or a freshness proof.
"""
import argparse
import csv
from pathlib import Path
import sqlite3
import tempfile
import time

import duckdb

MODULE_DIR = Path(__file__).resolve().parent
SQLITE_DATABASE = MODULE_DIR / "history.db"
PARQUET_TARGET = MODULE_DIR / "report_history.parquet"
COLUMNS = (
    "job_id", "machine_id", "site", "technician",
    "part_no", "part_price", "done_on",
)


def sqlite_metrics() -> tuple[int, float]:
    connection = sqlite3.connect(SQLITE_DATABASE)
    try:
        rows, total = connection.execute("""
            SELECT COUNT(*), ROUND(SUM(part_price), 2)
            FROM report_history
        """).fetchone()
    finally:
        connection.close()
    return int(rows), float(total or 0.0)


def export_source_csv(destination: Path) -> None:
    connection = sqlite3.connect(SQLITE_DATABASE)
    try:
        cursor = connection.execute(
            "SELECT job_id, machine_id, site, technician, part_no, part_price, done_on "
            "FROM report_history"
        )
        with destination.open("w", newline="", encoding="utf-8") as output:
            writer = csv.writer(output)
            writer.writerow(COLUMNS)
            while batch := cursor.fetchmany(50_000):
                writer.writerows(batch)
    finally:
        connection.close()


def build_temporary_parquet(csv_file: Path, parquet_file: Path) -> tuple[int, float]:
    csv_path = csv_file.as_posix().replace("'", "''")
    parquet_path = parquet_file.as_posix().replace("'", "''")
    connection = duckdb.connect(":memory:")
    try:
        connection.execute(f"""
            COPY (
                SELECT * FROM read_csv_auto(
                    '{csv_path}', header = true, encoding = 'utf-8'
                )
            )
            TO '{parquet_path}'
            (FORMAT PARQUET)
        """)
        rows, total = connection.execute(f"""
            SELECT COUNT(*), ROUND(SUM(part_price), 2)
            FROM read_parquet('{parquet_path}')
        """).fetchone()
    finally:
        connection.close()
    return int(rows), float(total or 0.0)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--check",
        action="store_true",
        help="compare SQLite and the rebuilt Parquet row count and aggregate sum",
    )
    args = parser.parse_args()

    if not SQLITE_DATABASE.exists():
        raise SystemExit(f"Missing source database: {SQLITE_DATABASE}")

    started = time.perf_counter()
    source_rows, source_sum = sqlite_metrics()

    with tempfile.TemporaryDirectory(
        prefix="module06-refresh-",
        dir=MODULE_DIR,
    ) as temporary:
        temp_dir = Path(temporary)
        csv_file = temp_dir / "history_export.csv"
        parquet_file = temp_dir / "report_history.parquet"

        export_source_csv(csv_file)
        target_rows, target_sum = build_temporary_parquet(csv_file, parquet_file)

        matches = (source_rows, source_sum) == (target_rows, target_sum)
        if args.check and not matches:
            elapsed = (time.perf_counter() - started) * 1000
            print(
                f"CHECK FAILED: SQLite=({source_rows}, {source_sum:.2f}) "
                f"Parquet=({target_rows}, {target_sum:.2f})"
            )
            print(f"elapsed_ms={elapsed:.1f}; existing Parquet file was not replaced")
            return 1

        PARQUET_TARGET.unlink(missing_ok=True)
        parquet_file.replace(PARQUET_TARGET)

    elapsed = (time.perf_counter() - started) * 1000
    size_mb = PARQUET_TARGET.stat().st_size / 1_000_000
    print(
        f"rows={target_rows} aggregate_sum={target_sum:.2f} "
        f"parquet_mb={size_mb:.2f} elapsed_ms={elapsed:.1f}"
    )
    if args.check:
        print("CHECK OK: row count and aggregate sum match SQLite.")
    else:
        print("Refresh complete. Use --check to verify against SQLite.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
