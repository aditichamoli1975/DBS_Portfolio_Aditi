
import sqlite3
import statistics
import time
from pathlib import Path

DB = Path(__file__).with_name("warehouse.db")

QUERY = """
SELECT
    c.city,
    COUNT(DISTINCT c.customer_id) AS customers,
    SUM(ol.qty * p.price) AS revenue
FROM customer c
JOIN orders o ON o.customer_id = c.customer_id
JOIN order_line ol ON ol.order_id = o.order_id
JOIN product p ON p.product_id = ol.product_id
WHERE o.ordered_on >= '2025-01-01'
  AND o.ordered_on < '2026-01-01'
GROUP BY c.city
ORDER BY revenue DESC;
"""

def benchmark(conn, label):
    times = []

    for _ in range(3):
        start = time.perf_counter()
        conn.execute(QUERY).fetchall()
        elapsed = time.perf_counter() - start
        times.append(elapsed)

    median = statistics.median(times)

    print(f"\n{label}")
    print("Runs:", [round(t * 1000, 2) for t in times], "ms")
    print("Median:", round(median * 1000, 2), "ms")

def show_plan(conn):
    print("\nQuery plan:")
    for row in conn.execute("EXPLAIN QUERY PLAN " + QUERY):
        print(row)

conn = sqlite3.connect(DB)

# Baseline: no additional indexes
conn.execute("DROP INDEX IF EXISTS ix_orders_ordered_on")
conn.execute("DROP INDEX IF EXISTS ix_orderline_order")
conn.execute("DROP INDEX IF EXISTS ix_orderline_product")
conn.commit()

benchmark(conn, "BASELINE - No additional indexes")
show_plan(conn)

# Index 1
conn.execute(
    "CREATE INDEX ix_orders_ordered_on ON orders(ordered_on)"
)
conn.commit()
benchmark(conn, "INDEX 1 - orders(ordered_on)")
show_plan(conn)

# Index 2
conn.execute(
    "CREATE INDEX ix_orderline_order ON order_line(order_id)"
)
conn.commit()
benchmark(conn, "INDEX 2 - order_line(order_id)")
show_plan(conn)

# Index 3
conn.execute(
    "CREATE INDEX ix_orderline_product ON order_line(product_id)"
)
conn.commit()
benchmark(conn, "INDEX 3 - order_line(product_id)")
show_plan(conn)

conn.close()
