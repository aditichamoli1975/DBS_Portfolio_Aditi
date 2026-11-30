import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("edge.db")

with sqlite3.connect(DB_PATH) as db:
    # Create tables
    db.executescript("""
        CREATE TABLE IF NOT EXISTS vibration_readings (
            reading_id INTEGER PRIMARY KEY,
            sensor_id INTEGER NOT NULL,
            vibration REAL NOT NULL,
            recorded_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS alarms (
            alarm_id INTEGER PRIMARY KEY,
            reading_id INTEGER NOT NULL,
            sensor_id INTEGER NOT NULL,
            vibration REAL NOT NULL,
            message TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS sensor_status_audit (
            audit_id INTEGER PRIMARY KEY,
            sensor_id INTEGER NOT NULL,
            old_status TEXT,
            new_status TEXT,
            changed_at TEXT DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS sensor_status (
            sensor_id INTEGER PRIMARY KEY,
            status TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );
    """)

    # Alarm trigger: create an alarm for high vibration
    db.executescript("""
        CREATE TRIGGER IF NOT EXISTS vibration_alarm_trigger
        AFTER INSERT ON vibration_readings
        WHEN NEW.vibration >= 2.7
        BEGIN
            INSERT INTO alarms (
                reading_id, sensor_id, vibration, message
            )
            VALUES (
                NEW.reading_id,
                NEW.sensor_id,
                NEW.vibration,
                'High vibration detected'
            );
        END;
    """)

    # Audit trigger: record status changes
    db.executescript("""
        CREATE TRIGGER IF NOT EXISTS sensor_status_audit_trigger
        AFTER UPDATE ON sensor_status
        BEGIN
            INSERT INTO sensor_status_audit (
                sensor_id, old_status, new_status
            )
            VALUES (
                OLD.sensor_id,
                OLD.status,
                NEW.status
            );
        END;
    """)

    print("Triggers created successfully.")