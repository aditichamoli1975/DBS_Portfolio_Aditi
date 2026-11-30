"""Exercise the Module 4 alarm and audit triggers.

Run after setup_db.py, ingest.py and apply_triggers.py.
"""
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("edge.db")

with sqlite3.connect(DB_PATH) as db:
    db.execute("PRAGMA foreign_keys = ON")

    # A new vibration reading over the threshold should create an alarm.
    db.execute(
        """
        INSERT INTO reading(sensor_id, ts, value, interval_s)
        VALUES (?, ?, ?, ?)
        """,
        (2, "2026-03-01 09:02:00", 2.7, 1),
    )

    alarms = db.execute(
        "SELECT sensor_id, ts, value, reason FROM alarm ORDER BY alarm_id"
    ).fetchall()
    print("Alarm records:")
    print(alarms)
    assert len(alarms) == 1
    assert alarms[0][2] == 2.7

    # An update should be recorded with both old and new values.
    db.execute(
        """
        UPDATE reading
        SET value = ?
        WHERE sensor_id = ? AND ts = ?
        """,
        (1.4, 2, "2026-03-01 09:02:00"),
    )

    audit = db.execute(
        "SELECT reading_id, old_value, new_value FROM audit ORDER BY audit_id"
    ).fetchall()
    print("\nAudit records:")
    print(audit)
    assert len(audit) == 1
    assert audit[0][1:] == (2.7, 1.4)

    db.commit()

print("PASS: insert alarm and update audit triggers both fired.")
