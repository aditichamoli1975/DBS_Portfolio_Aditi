"""Compare the dashboard query with one index configuration at a time.

Run after Module03/setup.sql has created warehouse.db:
    uv run python Module03/bench.py
"""
from pathlib import Path
import sqlite3
import statistics
import time

MODULE_DIR = Path(__file__).resolve().parent
DATABASE = MODULE_DIR / "warehouse.db"
OUTPUT = MODULE_DIR / "task2_results.txt"
REPEATS = 3

DASHBOARD_QUERY = """
SELECT customer.city,
       COUNT(DISTINCT customer.customer_id) AS customers,
       SUM(order_line.qty * product.price) AS revenue
FROM customer
JOIN orders ON orders.customer_id = customer.customer_id
JOIN order_line ON order_line.order_id = orders.order_id
JOIN product ON product.product_id = order_line.product_id
WHERE orders.ordered_on >= '2025-01-01'
  AND orders.ordered_on < '2026-01-01'
GROUP BY customer.city
ORDER BY revenue DESC
"""

INDEXES = (
    ("baseline: no additional index", None),
    ("orders(ordered_on)", "CREATE INDEX ix_orders_ordered_on ON orders(ordered_on)"),
    ("order_line(order_id)", "CREATE INDEX ix_orderline_order ON order_line(order_id)"),
    ("order_line(product_id)", "CREATE INDEX ix_orderline_product ON order_line(product_id)"),
)

RESET_INDEXES = (
    "DROP INDEX IF EXISTS ix_orders_ordered_on",
    "DROP INDEX IF EXISTS ix_orderline_order",
    "DROP INDEX IF EXISTS ix_orderline_product",
)


def explain(connection: sqlite3.Connection) -> list[str]:
    return [
        str(row)
        for row in connection.execute(
            "EXPLAIN QUERY PLAN " + DASHBOARD_QUERY
        )
    ]


def measure(connection: sqlite3.Connection) -> tuple[float, list[float], list[tuple]]:
    connection.execute(DASHBOARD_QUERY).fetchall()  # warm-up, not timed
    timings = []
    result = []
    for _ in range(REPEATS):
        started = time.perf_counter()
        result = connection.execute(DASHBOARD_QUERY).fetchall()
        timings.append((time.perf_counter() - started) * 1000)
    return statistics.median(timings), timings, result


def main() -> None:
    if not DATABASE.exists():
        raise SystemExit("warehouse.db is missing; run Module03/setup.sql first.")

    lines = [
        "MODULE 3 — DASHBOARD INDEX EXPERIMENT",
        f"Measured repetitions per configuration: {REPEATS}",
        "Each index is tested alone; indexes from earlier configurations are removed.",
        "",
    ]
    baseline_result = None

    with sqlite3.connect(DATABASE) as connection:
        for label, create_index in INDEXES:
            for statement in RESET_INDEXES:
                connection.execute(statement)
            if create_index:
                connection.execute(create_index)
            connection.commit()

            median, samples, rows = measure(connection)
            if baseline_result is None:
                baseline_result = rows
            elif rows != baseline_result:
                raise AssertionError(f"Result changed under configuration: {label}")

            lines.extend([
                f"Configuration: {label}",
                f"Median: {median:.3f} ms",
                "Runs (ms): " + ", ".join(f"{sample:.3f}" for sample in samples),
                "Result equivalence: PASS",
                "Query plan:",
                *explain(connection),
                "",
            ])

        for statement in RESET_INDEXES:
            connection.execute(statement)
        connection.commit()

    report = "\n".join(lines)
    OUTPUT.write_text(report, encoding="utf-8")
    print(report, end="")


if __name__ == "__main__":
    main()
