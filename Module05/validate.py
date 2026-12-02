"""Build the reporting projection and check the Module 5 data invariants."""
from pathlib import Path
import sqlite3

MODULE_DIR = Path(__file__).resolve().parent
DATABASE = MODULE_DIR / "normalize.db"
REPORT_SQL = MODULE_DIR / "task3-report.sql"


def scalar(connection: sqlite3.Connection, query: str) -> int:
    return int(connection.execute(query).fetchone()[0])


def main() -> None:
    if not DATABASE.exists():
        raise SystemExit("Missing normalize.db; run Module05/setup.py first.")

    with sqlite3.connect(DATABASE) as connection:
        connection.execute("PRAGMA foreign_keys = ON")
        connection.executescript(REPORT_SQL.read_text(encoding="utf-8-sig"))

        counts = {
            table: scalar(connection, f"SELECT COUNT(*) FROM {table}")
            for table in ("flat_jobpart", "job_part", "report_jobpart")
        }
        for table, count in counts.items():
            print(f"{table}: {count} rows")

        checks = {
            "machine-to-site dependency": """
                SELECT COUNT(*) FROM (
                    SELECT machine_id FROM flat_jobpart
                    GROUP BY machine_id HAVING COUNT(DISTINCT site) > 1
                )
            """,
            "part-to-price dependency": """
                SELECT COUNT(*) FROM (
                    SELECT part_no FROM flat_jobpart
                    GROUP BY part_no HAVING COUNT(DISTINCT part_price) > 1
                )
            """,
            "job-to-machine dependency": """
                SELECT COUNT(*) FROM (
                    SELECT job_id FROM flat_jobpart
                    GROUP BY job_id HAVING COUNT(DISTINCT machine_id) > 1
                )
            """,
        }
        failed = []
        for label, query in checks.items():
            violations = scalar(connection, query)
            print(f"{label}: {violations} violations")
            if violations:
                failed.append(label)

        foreign_key_issues = connection.execute(
            "PRAGMA foreign_key_check"
        ).fetchall()
        print(f"Foreign-key violations: {len(foreign_key_issues)}")

        if counts["flat_jobpart"] != counts["job_part"]:
            failed.append("flat and normalized job-part row counts differ")
        if counts["flat_jobpart"] != counts["report_jobpart"]:
            failed.append("flat and reporting row counts differ")
        if foreign_key_issues:
            failed.append("foreign-key check failed")

        if failed:
            raise RuntimeError("Validation failed: " + "; ".join(failed))

        print("Validation result: PASS")


if __name__ == "__main__":
    main()
