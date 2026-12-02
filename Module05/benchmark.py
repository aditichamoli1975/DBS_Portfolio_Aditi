"""Compare normalized and denormalized Module 5 report queries fairly.

The benchmark warms both queries, then alternates their execution order so
neither representation always benefits from running second on a warm cache.
Run from repository root after Module05/setup.py and Module05/normalize.py.
"""
import sqlite3
import statistics
import time
from pathlib import Path

DB_PATH = Path(__file__).with_name("normalize.db")
OUTPUT_PATH = Path(__file__).with_name("task3-performance.txt")
REPEATS = 7

NORMALIZED_QUERY = """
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

DENORMALIZED_QUERY = """
SELECT machine_id, site, technician,
       SUM(part_price) AS cost
FROM report_jobpart
WHERE done_on >= '2026-03-01'
GROUP BY machine_id, site, technician
ORDER BY machine_id, technician
"""


def main() -> None:
    if not DB_PATH.exists():
        raise SystemExit("Missing normalize.db; run Module05/setup.py and normalize.py first.")

    with sqlite3.connect(DB_PATH) as connection:
        connection.execute("PRAGMA foreign_keys = ON")
        connection.executescript("""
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

            CREATE INDEX ix_report_machine ON report_jobpart(machine_id);
        """)

        report_rows = connection.execute(
            "SELECT COUNT(*) FROM report_jobpart"
        ).fetchone()[0]

        # One untimed execution of each query warms both sides of the comparison.
        normalized_result = connection.execute(NORMALIZED_QUERY).fetchall()
        denormalized_result = connection.execute(DENORMALIZED_QUERY).fetchall()
        if normalized_result != denormalized_result:
            raise AssertionError("Normalized and denormalized query results differ.")

        samples = {"normalized": [], "denormalized": []}
        # Alternate order on every repeat: normalized first, then denormalized,
        # followed by denormalized first, then normalized, and so on.
        for repeat in range(REPEATS):
            order = (
                ("normalized", "denormalized")
                if repeat % 2 == 0
                else ("denormalized", "normalized")
            )
            for label in order:
                query = (
                    NORMALIZED_QUERY
                    if label == "normalized"
                    else DENORMALIZED_QUERY
                )
                started = time.perf_counter()
                result = connection.execute(query).fetchall()
                elapsed_ms = (time.perf_counter() - started) * 1000
                samples[label].append(elapsed_ms)
                if result != normalized_result:
                    raise AssertionError(f"{label} query result changed during benchmark.")

        normalized_plan = connection.execute(
            "EXPLAIN QUERY PLAN " + NORMALIZED_QUERY
        ).fetchall()
        denormalized_plan = connection.execute(
            "EXPLAIN QUERY PLAN " + DENORMALIZED_QUERY
        ).fetchall()

    normalized_median = statistics.median(samples["normalized"])
    denormalized_median = statistics.median(samples["denormalized"])
    lines = [
        f"Report rows: {report_rows}",
        f"Timed repetitions per query: {REPEATS}",
        "Method: one untimed warm-up per query; warm-cache timings interleaved with alternating order.",
        f"Normalized samples (ms): {[round(x, 3) for x in samples['normalized']]}",
        f"Denormalized samples (ms): {[round(x, 3) for x in samples['denormalized']]}",
        f"Normalized median: {normalized_median:.3f} ms",
        f"Denormalized median: {denormalized_median:.3f} ms",
        f"Result equivalence: PASS ({len(normalized_result)} grouped rows)",
        "",
        "Normalized query plan:",
        *[str(row) for row in normalized_plan],
        "",
        "Denormalized query plan:",
        *[str(row) for row in denormalized_plan],
    ]
    report = "\n".join(lines) + "\n"
    print(report, end="")
    OUTPUT_PATH.write_text(report, encoding="utf-8")


if __name__ == "__main__":
    main()
