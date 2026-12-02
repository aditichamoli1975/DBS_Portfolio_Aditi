"""Compare the transaction cost of three write shapes in the Module 5 fixture.

Each sample commits one flat row, one normalized job plus job-part pair, or
one reporting row. Results are medians over repeated trials, not universal
engine benchmarks.
"""
from pathlib import Path
import statistics
import sqlite3
import time

DATABASE = Path(__file__).with_name("normalize.db")
OUTPUT = Path(__file__).with_name("task3-write-cost.txt")
TRIALS = 15
FIRST_TEST_ID = 900_001
MACHINE_ID = "cnc-02"
PART_NO = "P-0001"
TECHNICIAN = "tech-test"
DONE_ON = "2026-04-01"


def timed_transaction(connection: sqlite3.Connection, operation) -> float:
    started = time.perf_counter()
    with connection:
        operation()
    return (time.perf_counter() - started) * 1000


def main() -> None:
    if not DATABASE.exists():
        raise SystemExit("Missing normalize.db; run the Module 5 pipeline first.")

    samples = {"flat": [], "normalized": [], "report": []}
    with sqlite3.connect(DATABASE) as connection:
        connection.execute("PRAGMA foreign_keys = ON")
        machine = connection.execute(
            "SELECT site FROM machine WHERE machine_id = ?",
            (MACHINE_ID,),
        ).fetchone()
        part = connection.execute(
            "SELECT part_price FROM part WHERE part_no = ?",
            (PART_NO,),
        ).fetchone()
        if machine is None or part is None:
            raise SystemExit("Required machine or part is missing from the fixture.")
        site, = machine
        part_price, = part

        report_exists = connection.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name='report_jobpart'"
        ).fetchone()
        if report_exists is None:
            raise SystemExit("Missing report_jobpart; run Module05/benchmark.py first.")

        try:
            for offset in range(TRIALS):
                job_id = FIRST_TEST_ID + offset

                samples["flat"].append(timed_transaction(
                    connection,
                    lambda job_id=job_id: connection.execute(
                        """
                        INSERT INTO flat_jobpart
                            (job_id, machine_id, site, technician, part_no, part_price, done_on)
                        VALUES (?, ?, ?, ?, ?, ?, ?)
                        """,
                        (job_id, MACHINE_ID, site, TECHNICIAN, PART_NO,
                         f"{part_price:.2f}", DONE_ON),
                    ),
                ))

                def insert_normalized(job_id=job_id):
                    connection.execute(
                        "INSERT INTO job VALUES (?, ?, ?, ?)",
                        (job_id, MACHINE_ID, TECHNICIAN, DONE_ON),
                    )
                    connection.execute(
                        "INSERT INTO job_part VALUES (?, ?)",
                        (job_id, PART_NO),
                    )

                samples["normalized"].append(
                    timed_transaction(connection, insert_normalized)
                )

                samples["report"].append(timed_transaction(
                    connection,
                    lambda job_id=job_id: connection.execute(
                        """
                        INSERT INTO report_jobpart
                            (job_id, machine_id, site, technician, part_no, part_price, done_on)
                        VALUES (?, ?, ?, ?, ?, ?, ?)
                        """,
                        (job_id, MACHINE_ID, site, TECHNICIAN, PART_NO, part_price, DONE_ON),
                    ),
                ))
        finally:
            with connection:
                for table in ("report_jobpart", "job_part", "job", "flat_jobpart"):
                    connection.execute(
                        f"DELETE FROM {table} WHERE job_id BETWEEN ? AND ?",
                        (FIRST_TEST_ID, FIRST_TEST_ID + TRIALS - 1),
                    )

    labels = {
        "flat": "Flat relation: one row",
        "normalized": "Normalized design: one job plus one job_part row",
        "report": "Reporting projection: one row",
    }
    lines = [
        f"Trials per write shape: {TRIALS}",
        "Statistic: median elapsed time per committed transaction",
        "Each trial uses a new job identifier; test rows are deleted afterward.",
    ]
    for key, label in labels.items():
        median = statistics.median(samples[key])
        values = ", ".join(f"{value:.3f}" for value in samples[key])
        lines.append(f"{label}: median {median:.3f} ms")
        lines.append(f"  samples (ms): {values}")

    report = "\n".join(lines) + "\n"
    print(report, end="")
    OUTPUT.write_text(report, encoding="utf-8")


if __name__ == "__main__":
    main()
