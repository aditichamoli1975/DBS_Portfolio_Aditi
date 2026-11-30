"""Run the equivalent dashboard aggregation against the local SQLite history DB."""
from pathlib import Path
import sqlite3

here = Path(__file__).parent
db_path = here / "history.db"
if not db_path.exists():
    raise SystemExit(f"Missing database: {db_path}. Run the Module06 preparation pipeline first.")

con = sqlite3.connect(db_path)
query = """
SELECT machine_id, site, technician, SUM(part_price) AS cost
FROM report_history
WHERE done_on >= '2026-01-01'
GROUP BY machine_id, site, technician
ORDER BY machine_id
"""
for row in con.execute(query):
    print(row)
con.close()
