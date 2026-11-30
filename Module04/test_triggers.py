import sqlite3

db = sqlite3.connect("Module04/edge.db")
db.execute("PRAGMA foreign_keys = ON")

# Update the vibration reading
db.execute("""
    UPDATE reading
    SET value = 1.4
    WHERE sensor_id = 2
    AND ts = '2026-03-01 09:05:00'
""")

# Display audit records
audit = db.execute("""
    SELECT reading_id, old_value, new_value
    FROM audit
""").fetchall()

print("Audit records:")
print(audit)

db.commit()
db.close()