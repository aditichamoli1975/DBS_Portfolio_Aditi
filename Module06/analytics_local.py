"""Run the same dashboard aggregation against the SQLite history database."""
from pathlib import Path
import sqlite3

DATABASE = Path(__file__).with_name("history.db")
QUERY = """
SELECT machine_id, site, technician, SUM(part_price) AS total_cost
FROM report_history
WHERE done_on >= '2026-01-01'
GROUP BY machine_id, site, technician
ORDER BY machine_id, site, technician
"""


def main() -> None:
    if not DATABASE.exists():
        raise SystemExit("history.db is missing; run Module06/prepare.py first.")

    connection = sqlite3.connect(DATABASE)
    try:
        rows = connection.execute(QUERY).fetchall()
    finally:
        connection.close()

    print(f"Source: {DATABASE.name}")
    print(f"Grouped rows: {len(rows)}")
    for row in rows:
        print(row)


if __name__ == "__main__":
    main()
