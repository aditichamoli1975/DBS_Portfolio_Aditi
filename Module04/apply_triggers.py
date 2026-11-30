import sqlite3
from pathlib import Path

db = sqlite3.connect("Module04/edge.db")
db.execute("PRAGMA foreign_keys = ON")

sql = Path("Module04/task3-triggers.sql").read_text(encoding="utf-8")
db.executescript(sql)

print("Triggers created:")
for row in db.execute(
    "SELECT name FROM sqlite_master WHERE type='trigger' ORDER BY name"
):
    print(row[0])

db.close()