import sqlite3
from pathlib import Path

db = "Module05/normalize.db"
con = sqlite3.connect(db)
con.execute("PRAGMA foreign_keys = ON")

for filename in ["task2-normalize.sql", "task3-report.sql"]:
    sql = Path("Module05", filename).read_text(encoding="utf-8-sig")
    con.executescript(sql)
    print(f"Executed: {filename}")

for table in ["flat_jobpart", "job_part", "report_jobpart"]:
    count = con.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    print(f"{table}: {count} rows")

print("Foreign key violations:", con.execute("PRAGMA foreign_key_check").fetchall())
con.close()
