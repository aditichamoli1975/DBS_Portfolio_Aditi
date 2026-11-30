import sqlite3
import time

N = 10_000

def benchmark(trigger_enabled):
    db = sqlite3.connect(":memory:")
    db.execute("PRAGMA foreign_keys = ON")

    db.executescript("""
        CREATE TABLE sensor (
            sensor_id INTEGER PRIMARY KEY,
            machine_id TEXT NOT NULL,
            metric TEXT NOT NULL,
            unit TEXT NOT NULL
        ) STRICT;

        INSERT INTO sensor VALUES
        (1, 'cnc-01', 'vib_rms', 'mm/s');

        CREATE TABLE reading (
            reading_id INTEGER PRIMARY KEY,
            sensor_id INTEGER NOT NULL REFERENCES sensor(sensor_id),
            ts TEXT NOT NULL,
            value REAL NOT NULL,
            interval_s INTEGER NOT NULL CHECK(interval_s > 0)
        ) STRICT;

        CREATE TABLE alarm (
            alarm_id INTEGER PRIMARY KEY,
            sensor_id INTEGER NOT NULL,
            ts TEXT NOT NULL,
            value REAL NOT NULL,
            reason TEXT NOT NULL
        ) STRICT;
    """)

    if trigger_enabled:
        db.executescript("""
            CREATE TRIGGER trg_vib_alarm
            AFTER INSERT ON reading
            FOR EACH ROW
            WHEN NEW.value > 2.0
            AND (
                SELECT metric FROM sensor
                WHERE sensor_id = NEW.sensor_id
            ) = 'vib_rms'
            BEGIN
                INSERT INTO alarm(sensor_id, ts, value, reason)
                VALUES (
                    NEW.sensor_id,
                    NEW.ts,
                    NEW.value,
                    'vibration over 2.0 mm/s'
                );
            END;
        """)

    rows = [
        (1, f"2026-03-01 10:{i // 60:02d}:{i % 60:02d}", 2.7, 1)
        for i in range(N)
    ]

    start = time.perf_counter()

    db.executemany("""
        INSERT INTO reading(sensor_id, ts, value, interval_s)
        VALUES (?, ?, ?, ?)
    """, rows)

    db.commit()
    elapsed = time.perf_counter() - start

    alarm_count = db.execute(
        "SELECT COUNT(*) FROM alarm"
    ).fetchone()[0]

    db.close()
    return elapsed, alarm_count


without_trigger, _ = benchmark(False)
with_trigger, alarm_count = benchmark(True)

print(f"Rows inserted: {N}")
print(f"Without trigger: {without_trigger:.6f} seconds")
print(f"With trigger:    {with_trigger:.6f} seconds")
print(f"Alarm rows:      {alarm_count}")
print(f"Overhead:        {(with_trigger / without_trigger - 1) * 100:.2f}%")