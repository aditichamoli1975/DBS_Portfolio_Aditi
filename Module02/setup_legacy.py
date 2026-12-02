"""Build the deliberately flawed maintenance database for Module 2.

The schema and rows reproduce the official course fixture exactly.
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
                site TEXT,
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
                done_on TEXT,
                parts_used TEXT
            );
        """)

        connection.executemany(
            "INSERT INTO machine VALUES (?, ?, ?, ?)",
            [
                ("cnc-01", "SN-88120", "Gütersloh", "2019-03-11"),
                ("cnc-02", "SN-88121", "Gütersloh", "2019-03-11"),
                ("cnc-03", "SN-88122", "Bielefeld", "2021-07-02"),
                ("RANDOM-NAME", "SN-90000", "Gütersloh", "unknown"),
            ],
        )
        connection.executemany(
            "INSERT INTO part VALUES (?, ?, ?)",
            [
                ("P-1001", "Ball bearing 6203", "12.50"),
                ("P-1002", "Spindle belt", "48.00"),
                ("P-1003", "Coolant filter", "9.90"),
                ("P-1003", "Coolant filter", "9.90"),
            ],
        )
        connection.executemany(
            "INSERT INTO maint_job VALUES (?, ?, ?, ?, ?)",
            [
                (1, "cnc-01", "Beier", "2026-01-08", "P-1001,P-1002"),
                (2, "cnc-02", "Klaas", "2026-02-14", "P-1003"),
                (3, "cnc-05", "Beier", "2026-02-20", "P-1001"),
                (4, "cnc-01", "Werther", "2026-03-01", None),
            ],
        )

        for table in ("machine", "part", "maint_job"):
            count = connection.execute(
                f"SELECT COUNT(*) FROM {table}"
            ).fetchone()[0]
            print(f"{table}: {count} rows")

        print("machine columns:", ", ".join(
            row[1] for row in connection.execute("PRAGMA table_info(machine)")
        ))
        print("maint_job columns:", ", ".join(
            row[1] for row in connection.execute("PRAGMA table_info(maint_job)")
        ))

    print(f"Created official flawed-schema fixture: {DB_PATH.name}")


if __name__ == "__main__":
    main()
