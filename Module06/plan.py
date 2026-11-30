import sqlite3
from pathlib import Path

import duckdb

here = Path(__file__).parent
parquet = here / "report_history.parquet"
db = here / "history.db"

query_duck = f"""
SELECT machine_id, site, technician, SUM(part_price) AS cost
FROM read_parquet('{parquet}')
WHERE done_on >= DATE '2026-01-01'
GROUP BY machine_id, site, technician
"""

query_sqlite = """
SELECT machine_id, site, technician, SUM(part_price) AS cost
FROM report_history
WHERE done_on >= '2026-01-01'
GROUP BY machine_id, site, technician
"""

con = duckdb.connect()

print("=== DuckDB EXPLAIN ANALYZE ===")
rows = con.execute("EXPLAIN ANALYZE " + query_duck).fetchall()

for row in rows:
    print(row[1])

print("\n=== SQLite EXPLAIN QUERY PLAN ===")
sq = sqlite3.connect(db)

for row in sq.execute(
    "EXPLAIN QUERY PLAN " + query_sqlite
):
    print(row)

con.close()
sq.close()
