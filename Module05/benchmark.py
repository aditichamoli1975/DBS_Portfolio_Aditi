"""Compare normalized and denormalized SQLite report queries.

Run from repository root after Module05/setup.py and Module05/normalize.py.
"""
import sqlite3
import statistics
import time
from pathlib import Path

DB_PATH = Path(__file__).with_name("normalize.db")
OUTPUT_PATH = Path(__file__).with_name("task3-performance.txt")
REPEATS = 7

con = sqlite3.connect(DB_PATH)
con.execute("PRAGMA foreign_keys = ON")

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
FROM job AS j
JOIN machine AS m ON j.machine_id = m.machine_id
JOIN job_part AS jp ON j.job_id = jp.job_id
JOIN part AS p ON jp.part_no = p.part_no;

CREATE INDEX ix_report_done_on ON report_jobpart(done_on);
CREATE INDEX IF NOT EXISTS ix_job_done_on ON job(done_on);
""")

normalized_query = """
SELECT m.machine_id, m.site, j.technician,
       SUM(p.part_price) AS cost
FROM job AS j
JOIN machine AS m ON j.machine_id = m.machine_id
JOIN job_part AS jp ON jp.job_id = j.job_id
JOIN part AS p ON p.part_no = jp.part_no
WHERE j.done_on >= '2026-03-01'
GROUP BY m.machine_id, m.site, j.technician
ORDER BY m.machine_id, j.technician
"""

denormalized_query = """
SELECT machine_id, site, technician,
       SUM(part_price) AS cost
FROM report_jobpart
WHERE done_on >= '2026-03-01'
GROUP BY machine_id, site, technician
ORDER BY machine_id, technician
"""


def run_query(query):
    return con.execute(query).fetchall()


def benchmark(query):
    samples = []
    result = None
    for _ in range(REPEATS):
        started = time.perf_counter()
        result = run_query(query)
        samples.append((time.perf_counter() - started) * 1000)
    return statistics.median(samples), samples, result


normalized_ms, normalized_runs, normalized_rows = benchmark(normalized_query)
denormalized_ms, denormalized_runs, denormalized_rows = benchmark(denormalized_query)

if normalized_rows != denormalized_rows:
    raise AssertionError("Normalized and denormalized query results differ")

report_rows = con.execute(
    "SELECT COUNT(*) FROM report_jobpart"
).fetchone()[0]

lines = [
    f"Report rows: {report_rows}",
    f"Runs per query: {REPEATS}; reported statistic: median",
    f"Normalized run times (ms): {[round(x, 3) for x in normalized_runs]}",
    f"Denormalized run times (ms): {[round(x, 3) for x in denormalized_runs]}",
    f"Normalized query median: {normalized_ms:.3f} ms",
    f"Denormalized query median: {denormalized_ms:.3f} ms",
    f"Result equivalence: PASS ({len(normalized_rows)} grouped rows)",
    "",
    "Normalized query plan:",
]
for row in con.execute("EXPLAIN QUERY PLAN " + normalized_query):
    lines.append(str(row))
lines.append("")
lines.append("Denormalized query plan:")
for row in con.execute("EXPLAIN QUERY PLAN " + denormalized_query):
    lines.append(str(row))

output = "\n".join(lines) + "\n"
print(output, end="")
OUTPUT_PATH.write_text(output, encoding="utf-8")
con.close()
