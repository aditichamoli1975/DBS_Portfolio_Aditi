-- Base sensor/reading schema follows the official HSBI Databases Module 4 task.
-- Source: https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/04-integrity-constraints-and-triggers.md
-- Module 04: Data Integrity, Constraints & Edge Triggers

PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS audit;
DROP TABLE IF EXISTS alarm;
DROP TABLE IF EXISTS reading;
DROP TABLE IF EXISTS sensor;

CREATE TABLE sensor (
    sensor_id INTEGER PRIMARY KEY,
    machine_id TEXT NOT NULL,
    metric TEXT NOT NULL
        CHECK (metric IN ('temp_c', 'vib_rms', 'spindle_load')),
    unit TEXT NOT NULL,
    UNIQUE (machine_id, metric)
) STRICT;

CREATE TABLE reading (
    reading_id INTEGER PRIMARY KEY,
    sensor_id INTEGER NOT NULL REFERENCES sensor(sensor_id),
    ts TEXT NOT NULL,
    value REAL NOT NULL,
    interval_s INTEGER NOT NULL CHECK (interval_s > 0),
    energy_j REAL GENERATED ALWAYS AS (value * interval_s) VIRTUAL,
    CHECK (value >= -273.15 AND value <= 5000)
) STRICT;