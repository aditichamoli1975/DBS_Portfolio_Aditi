"""Create a Zstandard Parquet copy and verify it against the source file."""
from pathlib import Path
import duckdb

MODULE_DIR = Path(__file__).resolve().parent
SOURCE = MODULE_DIR / "report_history.parquet"
TARGET = MODULE_DIR / "report_history_zstd.parquet"


def sql_path(path: Path) -> str:
    return path.as_posix().replace("'", "''")


def main() -> None:
    if not SOURCE.exists():
        raise SystemExit("report_history.parquet is missing; run to_parquet.py first.")

    source_sql = sql_path(SOURCE)
    target_sql = sql_path(TARGET)
    TARGET.unlink(missing_ok=True)

    connection = duckdb.connect(":memory:")
    try:
        connection.execute(f"""
            COPY (
                SELECT * FROM read_parquet('{source_sql}')
            )
            TO '{target_sql}'
            (FORMAT PARQUET, COMPRESSION ZSTD)
        """)
        source_rows, source_sum = connection.execute(f"""
            SELECT COUNT(*), ROUND(SUM(part_price), 2)
            FROM read_parquet('{source_sql}')
        """).fetchone()
        target_rows, target_sum = connection.execute(f"""
            SELECT COUNT(*), ROUND(SUM(part_price), 2)
            FROM read_parquet('{target_sql}')
        """).fetchone()
    finally:
        connection.close()

    if (source_rows, source_sum) != (target_rows, target_sum):
        raise AssertionError("Compressed Parquet copy does not match the source aggregate.")

    source_mb = SOURCE.stat().st_size / 1_000_000
    target_mb = TARGET.stat().st_size / 1_000_000
    saved_percent = (1 - target_mb / source_mb) * 100 if source_mb else 0.0

    print(f"Source (Snappy/default): {source_mb:.2f} MB")
    print(f"Target (Zstandard): {target_mb:.2f} MB")
    print(f"Size reduction: {saved_percent:.1f}%")
    print(f"Verified rows and rounded sum: {target_rows}, {target_sum:.2f}")


if __name__ == "__main__":
    main()
