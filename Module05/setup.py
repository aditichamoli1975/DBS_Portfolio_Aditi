"""Create the deterministic flat maintenance fixture for Module 5.

Run from the repository root:
    uv run python Module05/setup.py

The generator creates 20,000 jobs with ten distinct part rows per job.
The values are synthetic and are not measurements from a real facility.
"""
from datetime import date, timedelta
from pathlib import Path
import sqlite3

DATABASE = Path(__file__).with_name("normalize.db")
JOB_COUNT = 20_000
PARTS_PER_JOB = 10
MACHINE_COUNT = 50
PART_COUNT = 40


def make_job_part_rows():
    first_day = date(2026, 1, 1)

    for job_id in range(1, JOB_COUNT + 1):
        machine_number = ((job_id - 1) % MACHINE_COUNT) + 1
        machine_id = f"cnc-{machine_number:02d}"
        site = "Bielefeld" if machine_number == MACHINE_COUNT else "Gütersloh"
        technician = f"tech-{job_id % 7}"
        completed_on = (first_day + timedelta(days=job_id % 90)).isoformat()

        for slot in range(PARTS_PER_JOB):
            part_number = ((job_id * 7 + slot) % PART_COUNT) + 1
            part_no = f"P-{part_number:04d}"
            part_price = f"{5 + part_number:.2f}"

            yield (
                job_id,
                machine_id,
                site,
                technician,
                part_no,
                part_price,
                completed_on,
            )


def main() -> None:
    DATABASE.parent.mkdir(parents=True, exist_ok=True)
    if DATABASE.exists():
        DATABASE.unlink()

    with sqlite3.connect(DATABASE) as connection:
        connection.execute("""
            CREATE TABLE flat_jobpart (
                job_id INTEGER NOT NULL,
                machine_id TEXT NOT NULL,
                site TEXT NOT NULL,
                technician TEXT NOT NULL,
                part_no TEXT NOT NULL,
                part_price TEXT NOT NULL,
                done_on TEXT NOT NULL
            )
        """)
        connection.execute(
            "CREATE INDEX ix_flat_machine ON flat_jobpart(machine_id)"
        )
        connection.executemany(
            """
            INSERT INTO flat_jobpart
                (job_id, machine_id, site, technician, part_no, part_price, done_on)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            make_job_part_rows(),
        )
        row_count = connection.execute(
            "SELECT COUNT(*) FROM flat_jobpart"
        ).fetchone()[0]
        distinct_jobs = connection.execute(
            "SELECT COUNT(DISTINCT job_id) FROM flat_jobpart"
        ).fetchone()[0]
        distinct_parts = connection.execute(
            "SELECT COUNT(DISTINCT part_no) FROM flat_jobpart"
        ).fetchone()[0]

    expected = JOB_COUNT * PARTS_PER_JOB
    if row_count != expected or distinct_jobs != JOB_COUNT or distinct_parts != PART_COUNT:
        raise RuntimeError(
            f"Fixture check failed: rows={row_count}, jobs={distinct_jobs}, "
            f"parts={distinct_parts}; expected {expected}, {JOB_COUNT}, {PART_COUNT}"
        )

    print(f"Database created: {DATABASE}")
    print(f"Job-part rows: {row_count}")
    print(f"Distinct jobs: {distinct_jobs}")
    print(f"Distinct parts: {distinct_parts}")


if __name__ == "__main__":
    main()
