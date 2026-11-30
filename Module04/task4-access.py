import sqlite3
from pathlib import Path

db_path = Path(__file__).parent / "edge.db"

# 1. Create a view while the database is writable
db = sqlite3.connect(db_path)
db.execute("PRAGMA foreign_keys = ON")

db.execute("DROP VIEW IF EXISTS machine_health")

db.execute("""
    CREATE VIEW machine_health AS
    SELECT
        s.machine_id,
        s.metric,
        MAX(r.value) AS peak,
        COUNT(*) AS n
    FROM sensor s
    JOIN reading r USING(sensor_id)
    GROUP BY s.machine_id, s.metric
""")

db.commit()
db.close()

print("VIEW machine_health created.")

# 2. Open database in read-only mode
uri = db_path.resolve().as_uri() + "?mode=ro"
readonly_db = sqlite3.connect(uri, uri=True)

print("Reading count:",
      readonly_db.execute("SELECT COUNT(*) FROM reading").fetchone()[0])

print("Machine health:",
      readonly_db.execute("SELECT * FROM machine_health").fetchall())

# 3. Attempt a write operation
try:
    readonly_db.execute("DELETE FROM reading")
    print("Unexpected: DELETE succeeded")
except sqlite3.OperationalError as e:
    print("Write rejected as expected:", e)

readonly_db.close()