"""Build the deliberately flawed maintenance database for Module 2.

Run from the repository root:
    uv run python Module02/setup_legacy.py

The generated legacy.db is local exercise data and is excluded from Git.
"""
from pathlib import Path
import sqlite3

DB_PATH = Path(__file__).with_name("legacy.db")


def main() -> None:
    with sqlite3.connect(DB_PATH) as connection:
        connection.executescript("""
            DROP TABLE IF EXISTS maint_job;
            DROP TABLE IF EXISTS machine;
            DROP TABLE IF EXISTS part;

            -- Deliberately weak legacy design: no declared primary or foreign keys.
            CREATE TABLE machine (
                machine_name TEXT,
                serial_no TEXT,
                installed TEXT
            );

            CREATE TABLE part (
                part_no TEXT,
                description TEXT,
                unit_price TEXT
            );

            CREATE TABLE maint_job (
                job_id INTEGER,
                machine_name TEXT,
                technician TEXT,
                parts_used TEXT
            );
        """)

        connection.executemany(
            "INSERT INTO machine VALUES (?, ?, ?)",
            [
                ("cnc-01", "SN-88120", "2019-03-11"),
                ("cnc-02", "SN-77001", "2018-07-12"),
                ("cnc-03", "SN-66002", "2020-02-20"),
                ("RANDOM-NAME", "SN-00004", "unknown"),
            ],
        )
        connection.executemany(
            "INSERT INTO part VALUES (?, ?, ?)",
            [
                ("P-1001", "Ball bearing 6203", "12.50"),
                ("P-1002", "Industrial lubricant", "22.00"),
                ("P-1003", "Coolant filter", "9.90"),
                ("P-1003", "Coolant filter", "9.90"),
            ],
        )
        connection.executemany(
            "INSERT INTO maint_job VALUES (?, ?, ?, ?)",
            [
                (1, "cnc-01", "Beier", "P-1001,P-1002"),
                (2, "cnc-01", "Klaas", "P-1003"),
                (3, "cnc-05", "Werther", "P-1001"),
                (4, "cnc-02", "Beier", None),
            ],
        )

        for table in ("machine", "part", "maint_job"):
            count = connection.execute(
                f"SELECT COUNT(*) FROM {table}"
            ).fetchone()[0]
            print(f"{table}: {count} rows")

    print(f"Created reproducible flawed schema: {DB_PATH.name}")


if __name__ == "__main__":
    main()
