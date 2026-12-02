"""Course example: HSBI Databases Module 6a Parquet conversion.
Source: https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/06a-duckdb-analytical-engine.md
Retained as the assigned Parquet export exercise.
"""
import duckdb
from pathlib import Path

here = Path(__file__).parent
csv_path = here / "report_jobpart.csv"
parquet = here / "report_history.parquet"
csv_sql = csv_path.as_posix().replace("'", "''")
parquet_sql = parquet.as_posix().replace("'", "''")

parquet.unlink(missing_ok=True)
con = duckdb.connect()

con.execute(f"""
    COPY (
      SELECT r.job_id + k * 1000000 AS job_id,
             r.machine_id,
             r.site,
             r.technician,
             r.part_no,
             r.part_price,
             CAST(r.done_on AS DATE) + CAST(k * 91 AS INTEGER) AS done_on
      FROM read_csv_auto('{csv_sql}', header = true, encoding = 'utf-8') AS r,
           range(0, 10) t(k)
    ) TO '{parquet_sql}' (FORMAT parquet)
""")

print("parquet rows:", con.execute(
    f"SELECT COUNT(*) FROM read_parquet('{parquet_sql}')"
).fetchone()[0])

print("parquet MB  :", round(parquet.stat().st_size / 1e6, 2))

print("parquet sum :", con.execute(
    f"SELECT ROUND(SUM(part_price), 2) FROM read_parquet('{parquet}')"
).fetchone()[0])

# Release the database handle after the export has completed.
con.close()
