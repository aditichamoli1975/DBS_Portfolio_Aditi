import sqlite3

db = "Module05/normalize.db"
con = sqlite3.connect(db)

flat_rows = con.execute(
    "SELECT COUNT(*) FROM flat_jobpart WHERE site='Gütersloh'"
).fetchone()[0]

normalized_machines = con.execute(
    "SELECT COUNT(*) FROM machine WHERE site='Gütersloh'"
).fetchone()[0]

print("Rows requiring site update:")
print(f"Flat table: {flat_rows}")
print(f"Normalized machine table: {normalized_machines}")

page_count = con.execute("PRAGMA page_count").fetchone()[0]
page_size = con.execute("PRAGMA page_size").fetchone()[0]
total_kb = page_count * page_size / 1024

print(f"\nDatabase total size: {total_kb:.2f} KB")

try:
    sizes = con.execute("""
        SELECT name, SUM(pgsize)
        FROM dbstat
        GROUP BY name
        ORDER BY SUM(pgsize) DESC
    """).fetchall()

    print("\nStorage by table (KB):")
    for name, bytes_used in sizes:
        print(f"{name}: {bytes_used / 1024:.2f} KB")

except sqlite3.OperationalError as e:
    print("dbstat unavailable:", e)

con.close()
