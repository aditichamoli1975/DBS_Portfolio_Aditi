"""Run the dashboard aggregation against the Parquet analytical copy."""
from pathlib import Path
import duckdb

PARQUET_FILE = Path(__file__).with_name("report_history.parquet")
QUERY_TEMPLATE = """
SELECT machine_id, site, technician, SUM(part_price) AS total_cost
FROM read_parquet('{source}')
WHERE done_on >= DATE '2026-01-01'
GROUP BY machine_id, site, technician
ORDER BY machine_id, site, technician
"""


def main() -> None:
    if not PARQUET_FILE.exists():
        raise SystemExit("Parquet file missing; run prepare.py and to_parquet.py first.")

    source = PARQUET_FILE.as_posix().replace("'", "''")
    connection = duckdb.connect(":memory:")
    try:
        result = connection.execute(
            QUERY_TEMPLATE.format(source=source)
        ).fetchall()
    finally:
        connection.close()

    print(f"Source: {PARQUET_FILE.name}")
    print(f"Grouped rows: {len(result)}")
    for row in result:
        print(row)


if __name__ == "__main__":
    main()
