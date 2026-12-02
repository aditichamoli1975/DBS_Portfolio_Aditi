"""Measure the cost of changing one machine's site in both Module 5 designs.

Each update is rolled back, so the generated database is left unchanged.
The normalized design updates one machine row; the report projection updates
all duplicated rows for that machine. Timings are local observations only.
"""
from pathlib import Path
import statistics
import sqlite3
import time

DATABASE = Path(__file__).with_name("normalize.db")
OUTPUT = Path(__file__).with_name("task3-update-cost.txt")
TARGET_MACHINE = "cnc-02"
NEW_SITE = "Update-test-site"
TRIALS = 7


def timed_rollback_update(connection: sqlite3.Connection, sql: str) -> tuple[float, int]:
    connection.execute("BEGIN")
    started = time.perf_counter()
    cursor = connection.execute(sql, (NEW_SITE, TARGET_MACHINE))
    elapsed_ms = (time.perf_counter() - started) * 1000
    affected = cursor.rowcount
    connection.rollback()
    return elapsed_ms, affected


def main() -> None:
    if not DATABASE.exists():
        raise SystemExit("Missing normalize.db; run the Module 5 pipeline first.")

    with sqlite3.connect(DATABASE, isolation_level=None) as connection:
        for table in ("machine", "report_jobpart"):
            exists = connection.execute(
                "SELECT 1 FROM sqlite_master WHERE type='table' AND name=?",
                (table,),
            ).fetchone()
            if exists is None:
                raise SystemExit(f"Missing {table}; run the Module 5 pipeline first.")

        normalized_sql = "UPDATE machine SET site = ? WHERE machine_id = ?"
        report_sql = "UPDATE report_jobpart SET site = ? WHERE machine_id = ?"

        # Warm each update path once and roll it back before collecting samples.
        _, normalized_rows = timed_rollback_update(connection, normalized_sql)
        _, report_rows = timed_rollback_update(connection, report_sql)

        normalized_samples = []
        report_samples = []
        for trial in range(TRIALS):
            order = (
                ("normalized", "report")
                if trial % 2 == 0
                else ("report", "normalized")
            )
            for design in order:
                if design == "normalized":
                    elapsed, affected = timed_rollback_update(connection, normalized_sql)
                    normalized_samples.append(elapsed)
                    if affected != normalized_rows:
                        raise AssertionError("Normalized update row count changed.")
                else:
                    elapsed, affected = timed_rollback_update(connection, report_sql)
                    report_samples.append(elapsed)
                    if affected != report_rows:
                        raise AssertionError("Report update row count changed.")

        normalized_after = connection.execute(
            "SELECT site FROM machine WHERE machine_id = ?", (TARGET_MACHINE,)
        ).fetchone()[0]
        report_after = connection.execute(
            "SELECT COUNT(*) FROM report_jobpart WHERE machine_id = ? AND site = ?",
            (TARGET_MACHINE, normalized_after),
        ).fetchone()[0]
        if report_after != report_rows:
            raise AssertionError("Rollback did not restore report projection values.")

    lines = [
        f"Machine selected: {TARGET_MACHINE}",
        "Operation: set site to a temporary value, measure UPDATE, then ROLLBACK.",
        f"Trials per design: {TRIALS}; update order alternated.",
        f"Normalized rows changed per trial: {normalized_rows}",
        f"Report rows changed per trial: {report_rows}",
        f"Normalized update samples (ms): {[round(x, 3) for x in normalized_samples]}",
        f"Report update samples (ms): {[round(x, 3) for x in report_samples]}",
        f"Normalized median: {statistics.median(normalized_samples):.3f} ms",
        f"Report median: {statistics.median(report_samples):.3f} ms",
        "Persistence check: PASS (all test updates were rolled back).",
    ]
    report = "\n".join(lines) + "\n"
    print(report, end="")
    OUTPUT.write_text(report, encoding="utf-8")


if __name__ == "__main__":
    main()
