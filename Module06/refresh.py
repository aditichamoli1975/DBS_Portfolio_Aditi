from pathlib import Path
import argparse
import csv
import sqlite3
import tempfile
import time

import duckdb


here = Path(__file__).parent
db_path = here / "history.db"
parquet_path = here / "report_history.parquet"


def sql_path(path):
    return str(path).replace("\\", "/").replace("'", "''")


def refresh():
    started = time.perf_counter()

    # Read the source data and its expected metrics from SQLite
    sqlite_conn = sqlite3.connect(db_path)

    sqlite_rows, sqlite_sum = sqlite_conn.execute("""
        SELECT COUNT(*), ROUND(SUM(part_price), 2)
        FROM report_history
    """).fetchone()

    # Export SQLite data to a temporary CSV
    with tempfile.NamedTemporaryFile(
        mode="w",
        encoding="utf-8",
        newline="",
        suffix=".csv",
        delete=False,
    ) as temp:
        temp_path = Path(temp.name)

        writer = csv.writer(temp)
        writer.writerow([
            "job_id", "machine_id", "site", "technician",
            "part_no", "part_price", "done_on"
        ])

        cursor = sqlite_conn.execute("SELECT * FROM report_history")

        while True:
            batch = cursor.fetchmany(50000)
            if not batch:
                break
            writer.writerows(batch)

    sqlite_conn.close()

    # Rebuild Parquet with DuckDB
    con = duckdb.connect()

    csv_sql = sql_path(temp_path)
    parquet_sql = sql_path(parquet_path)

    con.execute(f"""
        COPY (
            SELECT *
            FROM read_csv_auto(
                '{csv_sql}',
                header = true,
                encoding = 'utf-8'
            )
        )
        TO '{parquet_sql}'
        (FORMAT parquet)
    """)

    # Check the rebuilt Parquet
    parquet_rows, parquet_sum = con.execute(f"""
        SELECT COUNT(*), ROUND(SUM(part_price), 2)
        FROM read_parquet('{parquet_sql}')
    """).fetchone()

    con.close()
    temp_path.unlink(missing_ok=True)

    elapsed_ms = (time.perf_counter() - started) * 1000
    size_mb = parquet_path.stat().st_size / 1_000_000

    print(
        f"rows={parquet_rows} "
        f"checksum={parquet_sum:.2f} "
        f"parquet_mb={size_mb:.2f} "
        f"elapsed_ms={elapsed_ms:.1f}"
    )

    return (
        sqlite_rows, sqlite_sum,
        parquet_rows, parquet_sum
    )


parser = argparse.ArgumentParser()
parser.add_argument("--check", action="store_true")
args = parser.parse_args()

if not db_path.exists():
    raise SystemExit(f"Missing database: {db_path}")

sqlite_rows, sqlite_sum, parquet_rows, parquet_sum = refresh()

if args.check:
    print(
        f"SQLite: rows={sqlite_rows}, checksum={sqlite_sum:.2f} | "
        f"Parquet: rows={parquet_rows}, checksum={parquet_sum:.2f}"
    )

    if (
        sqlite_rows != parquet_rows
        or sqlite_sum != parquet_sum
    ):
        raise SystemExit(1)

    print("CHECK OK")
