"""Amortize the single-day lookup so sub-millisecond runs can be compared.

Run after Module03/bench.py:
    uv run python Module03/single_day_benchmark.py
"""
from pathlib import Path
import sqlite3
import statistics
import time

MODULE_DIR = Path(__file__).resolve().parent
DATABASE = MODULE_DIR / "warehouse.db"
OUTPUT = MODULE_DIR / "task2_results.txt"
BATCH_SIZE = 100
REPEATS = 3

QUERY = """
SELECT orders.order_id, orders.ordered_on, customer.name
FROM orders
JOIN customer ON customer.customer_id = orders.customer_id
WHERE orders.ordered_on = '2026-02-14'
"""


def plan(connection: sqlite3.Connection) -> list[str]:
    return [
        str(row)
        for row in connection.execute("EXPLAIN QUERY PLAN " + QUERY)
    ]


def measure(connection: sqlite3.Connection) -> tuple[float, list[float], int]:
    connection.execute(QUERY).fetchall()  # warm-up
    per_query_ms = []
    row_count = 0
    for _ in range(REPEATS):
        started = time.perf_counter()
        for _ in range(BATCH_SIZE):
            rows = connection.execute(QUERY).fetchall()
        elapsed = (time.perf_counter() - started) * 1000
        per_query_ms.append(elapsed / BATCH_SIZE)
        row_count = len(rows)
    return statistics.median(per_query_ms), per_query_ms, row_count


def main() -> None:
    if not DATABASE.exists():
        raise SystemExit("warehouse.db is missing; run Module03/setup.sql first.")

    report = [
        "",
        "SINGLE-DAY LOOKUP — AMORTIZED BATCH",
        f"Queries per timed batch: {BATCH_SIZE}",
        f"Timed batches: {REPEATS}",
    ]

    with sqlite3.connect(DATABASE) as connection:
        for statement in (
            "DROP INDEX IF EXISTS ix_orders_ordered_on",
        ):
            connection.execute(statement)
        connection.commit()
        before, before_runs, before_count = measure(connection)
        before_plan = plan(connection)

        connection.execute(
            "CREATE INDEX ix_orders_ordered_on ON orders(ordered_on)"
        )
        connection.commit()
        after, after_runs, after_count = measure(connection)
        after_plan = plan(connection)

        if before_count != after_count:
            raise AssertionError("The indexed and unindexed queries returned different row counts.")

    report.extend([
        "",
        "Before date index:",
        f"Rows per query: {before_count}",
        f"Median per query: {before:.4f} ms",
        "Batch timings per query (ms): " + ", ".join(f"{value:.4f}" for value in before_runs),
        "Plan:",
        *before_plan,
        "",
        "After date index:",
        f"Rows per query: {after_count}",
        f"Median per query: {after:.4f} ms",
        "Batch timings per query (ms): " + ", ".join(f"{value:.4f}" for value in after_runs),
        "Plan:",
        *after_plan,
        "",
    ])

    with OUTPUT.open("a", encoding="utf-8") as file:
        file.write("\n".join(report))
    print("\n".join(report))


if __name__ == "__main__":
    main()
