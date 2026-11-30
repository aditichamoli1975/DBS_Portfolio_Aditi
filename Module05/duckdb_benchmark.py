
import sqlite3
import time
import duckdb

sqlite_db = sqlite3.connect("normalize.db")
duck = duckdb.connect("task5.duckdb")

# Load the SQLite scanner and attach the existing database read-only
duck.execute("INSTALL sqlite")
duck.execute("LOAD sqlite")
duck.execute("ATTACH 'normalize.db' AS source (TYPE SQLITE, READ_ONLY)")

# Copy the same source tables into DuckDB
for table in ["job", "machine", "job_part", "part"]:
    duck.execute(
        f"CREATE OR REPLACE TABLE {table} AS SELECT * FROM source.main.{table}"
    )

# Build the denormalized reporting table
duck.execute("""
CREATE OR REPLACE TABLE report_jobpart AS
SELECT
    j.job_id,
    m.machine_id,
    m.site,
    j.technician,
    jp.part_no,
    p.part_price,
    j.done_on
FROM job j
JOIN machine m ON j.machine_id = m.machine_id
JOIN job_part jp ON j.job_id = jp.job_id
JOIN part p ON jp.part_no = p.part_no
""")

normalized_query = """
SELECT m.machine_id, m.site, j.technician,
       SUM(p.part_price) AS cost
FROM job j
JOIN machine m ON j.machine_id = m.machine_id
JOIN job_part jp ON j.job_id = jp.job_id
JOIN part p ON jp.part_no = p.part_no
WHERE CAST(j.done_on AS DATE) >= CAST('2026-03-01' AS DATE)
GROUP BY m.machine_id, m.site, j.technician
"""

denormalized_query = """
SELECT machine_id, site, technician,
       SUM(part_price) AS cost
FROM report_jobpart
WHERE CAST(done_on AS DATE) >= CAST('2026-03-01' AS DATE)
GROUP BY machine_id, site, technician
"""

def benchmark(query):
    times = []
    for _ in range(5):
        start = time.perf_counter()
        duck.execute(query).fetchall()
        times.append((time.perf_counter() - start) * 1000)
    return sum(times) / len(times)

normalized_ms = benchmark(normalized_query)
denormalized_ms = benchmark(denormalized_query)

rows = duck.execute(
    "SELECT COUNT(*) FROM report_jobpart"
).fetchone()[0]

with open("task5-duckdb-results.txt", "w", encoding="utf-8") as f:
    f.write(f"Report rows: {rows}\n")
    f.write(f"DuckDB normalized query average: {normalized_ms:.3f} ms\n")
    f.write(f"DuckDB denormalized query average: {denormalized_ms:.3f} ms\n")

print(f"Report rows: {rows}")
print(f"DuckDB normalized query average: {normalized_ms:.3f} ms")
print(f"DuckDB denormalized query average: {denormalized_ms:.3f} ms")
print("Results saved to task5-duckdb-results.txt")

duck.execute("DETACH source")
duck.close()
sqlite_db.close()
