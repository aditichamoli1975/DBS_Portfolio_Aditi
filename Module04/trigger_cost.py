"""Measure the write-path cost of the Module 4 alarm trigger.

Each trial uses an in-memory database and identical generated readings. The
result is specific to the local Python/SQLite build and is not a universal ratio.
"""
from datetime import datetime, timedelta
import statistics
import sqlite3
import time
from pathlib import Path

OUTPUT = Path(__file__).with_name("task3-performance.txt")
ROWS_PER_TRIAL = 10_000
TRIALS = 5


def make_rows():
    start = datetime(2026, 3, 1, 10, 0, 0)
    return [
        (1, (start + timedelta(seconds=index)).strftime("%Y-%m-%d %H:%M:%S"), 2.7, 1)
        for index in range(ROWS_PER_TRIAL)
    ]


def run_trial(with_trigger: bool) -> tuple[float, int]:
    readings = make_rows()
    with sqlite3.connect(":memory:") as connection:
        connection.execute("PRAGMA foreign_keys = ON")
        connection.executescript("""
            CREATE TABLE sensor (
                sensor_id INTEGER PRIMARY KEY,
                metric TEXT NOT NULL
            ) STRICT;
            INSERT INTO sensor VALUES (1, 'vib_rms');

            CREATE TABLE reading (
                reading_id INTEGER PRIMARY KEY,
                sensor_id INTEGER NOT NULL REFERENCES sensor(sensor_id),
                ts TEXT NOT NULL,
                value REAL NOT NULL,
                interval_s INTEGER NOT NULL CHECK (interval_s > 0)
            ) STRICT;

            CREATE TABLE alarm (
                alarm_id INTEGER PRIMARY KEY,
                sensor_id INTEGER NOT NULL,
                ts TEXT NOT NULL,
                value REAL NOT NULL,
                reason TEXT NOT NULL
            ) STRICT;
        """)
        if with_trigger:
            connection.executescript("""
                CREATE TRIGGER alarm_on_high_vibration
                AFTER INSERT ON reading
                FOR EACH ROW
                WHEN NEW.value > 2.0
                 AND (SELECT metric FROM sensor WHERE sensor_id = NEW.sensor_id) = 'vib_rms'
                BEGIN
                    INSERT INTO alarm(sensor_id, ts, value, reason)
                    VALUES (NEW.sensor_id, NEW.ts, NEW.value, 'vibration over 2.0 mm/s');
                END;
            """)

        started = time.perf_counter()
        connection.executemany(
            """
            INSERT INTO reading(sensor_id, ts, value, interval_s)
            VALUES (?, ?, ?, ?)
            """,
            readings,
        )
        connection.commit()
        elapsed = time.perf_counter() - started
        alarm_count = connection.execute(
            "SELECT COUNT(*) FROM alarm"
        ).fetchone()[0]

    return elapsed, alarm_count


def main() -> None:
    without_trigger = []
    with_trigger = []
    for _ in range(TRIALS):
        elapsed, alarms = run_trial(False)
        without_trigger.append(elapsed)
        if alarms != 0:
            raise AssertionError("Alarm rows appeared when the trigger was absent.")

        elapsed, alarms = run_trial(True)
        with_trigger.append(elapsed)
        if alarms != ROWS_PER_TRIAL:
            raise AssertionError("The alarm trigger did not create one alarm per qualifying reading.")

    baseline = statistics.median(without_trigger)
    triggered = statistics.median(with_trigger)
    overhead = ((triggered / baseline) - 1) * 100 if baseline else float("inf")
    lines = [
        f"Rows per trial: {ROWS_PER_TRIAL}",
        f"Trials per configuration: {TRIALS}",
        f"Median without trigger: {baseline:.6f} seconds",
        f"Median with trigger: {triggered:.6f} seconds",
        f"Median overhead: {overhead:.2f}%",
        "Alarm count with trigger: 10000 per trial",
        "Timing covers executemany plus commit; database creation is excluded.",
    ]
    report = "\n".join(lines) + "\n"
    print(report, end="")
    OUTPUT.write_text(report, encoding="utf-8")


if __name__ == "__main__":
    main()
