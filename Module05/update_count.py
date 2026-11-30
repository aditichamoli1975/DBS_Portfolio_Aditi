import sqlite3

con = sqlite3.connect("Module05/normalize.db")

flat = con.execute(
    "SELECT COUNT(*) FROM flat_jobpart WHERE machine_id = 'cnc-02'"
).fetchone()[0]

normalized = con.execute(
    "SELECT COUNT(*) FROM machine WHERE machine_id = 'cnc-02'"
).fetchone()[0]

print("Flat table rows for cnc-02:", flat)
print("Normalized machine rows updated:", normalized)

con.close()
