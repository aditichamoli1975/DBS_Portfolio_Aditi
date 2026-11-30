
import sqlite3
import statistics
import time
from pathlib import Path

DB = Path(__file__).with_name("warehouse.db")

QUERY = """
SELECT o.order_id, o.ordered_on, c.name
FROM orders o
JOIN customer c ON c.customer_id = o.customer_id
WHERE o.ordered_on = '2026-02-14';
"""

def benchmark(conn, label):
    times = []

    for _ in range(3):
        start = time.perf_counter()
        rows = conn.execute(QUERY).fetchall()
        elapsed = time.perf_counter() - start
        times.append(elapsed)

    print(f"\n{label}")
    print("Rows returned:", len(rows))
    print("Runs (ms):", [round(t * 1000, 3) for t in times])
    print("Median (ms):", round(statistics.median(times) * 1000, 3))

    print("Query plan:")
    for row in conn.execute("EXPLAIN QUERY PLAN " + QUERY):
        print(row)

conn = sqlite3.connect(DB)

# Test without the date index
conn.execute("DROP INDEX IF EXISTS ix_orders_ordered_on")
conn.commit()
benchmark(conn, "BEFORE INDEX")

# Test with the date index
conn.execute(
    "CREATE INDEX ix_orders_ordered_on ON orders(ordered_on)"
)
conn.commit()
benchmark(conn, "AFTER INDEX")

conn.close()
