import sqlite3
import time

db = "Module05/normalize.db"
con = sqlite3.connect(db)
con.execute("PRAGMA foreign_keys = ON")

job_id = 20001
machine_id = "cnc-02"
site = "Gütersloh"
technician = "tech-1"
part_no = "P-0001"
part_price = 6.00
done_on = "2026-04-01"

# Flat table write
start = time.perf_counter()
con.execute("""
    INSERT INTO flat_jobpart
    VALUES (?, ?, ?, ?, ?, ?, ?)
""", (
    job_id, machine_id, site, technician,
    part_no, f"{part_price:.2f}", done_on
))
con.commit()
flat_ms = (time.perf_counter() - start) * 1000

# Normalized write: one job + one job_part row
start = time.perf_counter()
con.execute("""
    INSERT INTO job
    VALUES (?, ?, ?, ?)
""", (job_id, machine_id, technician, done_on))

con.execute("""
    INSERT INTO job_part
    VALUES (?, ?)
""", (job_id, part_no))
con.commit()
normalized_ms = (time.perf_counter() - start) * 1000

# Denormalized report write
start = time.perf_counter()
con.execute("""
    INSERT INTO report_jobpart
    VALUES (?, ?, ?, ?, ?, ?, ?)
""", (
    job_id, machine_id, site, technician,
    part_no, part_price, done_on
))
con.commit()
report_ms = (time.perf_counter() - start) * 1000

print(f"Flat table insert: {flat_ms:.3f} ms")
print(f"Normalized insert (job + job_part): {normalized_ms:.3f} ms")
print(f"Report table insert: {report_ms:.3f} ms")

with open("Module05/task3-write-cost.txt", "w", encoding="utf-8") as f:
    f.write(f"Flat table insert: {flat_ms:.3f} ms\n")
    f.write(f"Normalized insert (job + job_part): {normalized_ms:.3f} ms\n")
    f.write(f"Report table insert: {report_ms:.3f} ms\n")

# Remove test records
con.execute("DELETE FROM report_jobpart WHERE job_id = ?", (job_id,))
con.execute("DELETE FROM job_part WHERE job_id = ?", (job_id,))
con.execute("DELETE FROM job WHERE job_id = ?", (job_id,))
con.execute("DELETE FROM flat_jobpart WHERE job_id = ?", (job_id,))
con.commit()

print("Test rows cleaned up.")
con.close()
