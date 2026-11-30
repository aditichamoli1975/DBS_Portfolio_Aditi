"""Run analytical queries over the Module06 Parquet export using DuckDB.

Requires duckdb. Expected file: Module06/report_history.parquet.
This file documents the query shape; the dataset itself is not committed.
"""
from pathlib import Path
import duckdb

here = Path(__file__).parent
parquet_path = here / "report_history.parquet"
if not parquet_path.exists():
    raise SystemExit(f"Missing dataset: {parquet_path}. Run the Module06 refresh pipeline first.")

con = duckdb.connect()
query = f"""
SELECT machine_id, site, technician, SUM(part_price) AS cost
FROM read_parquet('{parquet_path.as_posix()}')
WHERE done_on >= DATE '2026-01-01'
GROUP BY machine_id, site, technician
ORDER BY machine_id
"""
for row in con.execute(query).fetchall():
    print(row)
con.close()
