import sqlite3
import time

db = "Module05/normalize.db"
con = sqlite3.connect(db)

con.executescript("""
DROP TABLE IF EXISTS report_jobpart;

CREATE TABLE report_jobpart AS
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
JOIN part p ON jp.part_no = p.part_no;

CREATE INDEX ix_report_done_on
ON report_jobpart(done_on);

CREATE INDEX ix_job_done_on
ON job(done_on);
""")

normalized_query = """
SELECT m.machine_id, m.site, j.technician,
       SUM(p.part_price) AS cost
FROM job j
JOIN machine m ON j.machine_id = m.machine_id
JOIN job_part jp ON j.job_id = jp.job_id
JOIN part p ON jp.part_no = p.part_no
WHERE j.done_on >= date('2026-03-01')
GROUP BY m.machine_id, j.technician
"""

denormalized_query = """
SELECT machine_id, site, technician,
       SUM(part_price) AS cost
FROM report_jobpart
WHERE done_on >= date('2026-03-01')
GROUP BY machine_id, technician
"""

def benchmark(query):
    times = []
    for _ in range(5):
        start = time.perf_counter()
        con.execute(query).fetchall()
        times.append((time.perf_counter() - start) * 1000)
    return sum(times) / len(times)

normalized_ms = benchmark(normalized_query)
denormalized_ms = benchmark(denormalized_query)

report_rows = con.execute(
    "SELECT COUNT(*) FROM report_jobpart"
).fetchone()[0]

with open("Module05/task3-performance.txt", "w", encoding="utf-8") as f:
    f.write(f"Report rows: {report_rows}\n")
    f.write(f"Normalized query average: {normalized_ms:.3f} ms\n")
    f.write(f"Denormalized query average: {denormalized_ms:.3f} ms\n")
    f.write("\nNormalized query plan:\n")
    for row in con.execute("EXPLAIN QUERY PLAN " + normalized_query):
        f.write(str(row) + "\n")
    f.write("\nDenormalized query plan:\n")
    for row in con.execute("EXPLAIN QUERY PLAN " + denormalized_query):
        f.write(str(row) + "\n")

print(f"Report rows: {report_rows}")
print(f"Normalized query average: {normalized_ms:.3f} ms")
print(f"Denormalized query average: {denormalized_ms:.3f} ms")
print("Benchmark and query plans saved to Module05/task3-performance.txt")

con.close()
