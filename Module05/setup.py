import sqlite3
from pathlib import Path
from datetime import date, timedelta

db_path = Path("Module05/normalize.db")
db_path.parent.mkdir(exist_ok=True)

if db_path.exists():
    db_path.unlink()

con = sqlite3.connect(db_path)

con.execute("""
CREATE TABLE flat_jobpart (
    job_id INTEGER,
    machine_id TEXT,
    site TEXT,
    technician TEXT,
    part_no TEXT,
    part_price TEXT,
    done_on TEXT
)
""")

def rows():
    for job in range(1, 20001):
        machine_num = (job % 50) + 1
        machine = f"cnc-{machine_num:02d}"
        site = "Bielefeld" if job % 50 == 0 else "Gütersloh"
        technician = f"tech-{job % 7}"
        done_on = (date(2026, 1, 1) + timedelta(days=job % 90)).isoformat()

        for k in range(1, 11):
            part_num = ((k - 1) % 40) + 1
            part_no = f"P-{part_num:04d}"
            part_price = f"{5 + (part_num % 40):.2f}"

            yield (
                job, machine, site, technician,
                part_no, part_price, done_on
            )

con.executemany("""
INSERT INTO flat_jobpart
VALUES (?, ?, ?, ?, ?, ?, ?)
""", rows())

con.execute("""
CREATE INDEX ix_flat_machine
ON flat_jobpart(machine_id)
""")

con.commit()

count = con.execute(
    "SELECT COUNT(*) FROM flat_jobpart"
).fetchone()[0]

print(f"Database created: {db_path}")
print(f"Rows: {count}")

con.close()
