-- Module 04 - Task A Follow-up Tests

PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS t2;

CREATE TABLE t2 (
    sensor_id INTEGER NOT NULL,
    metric TEXT NOT NULL
        CHECK (metric IN ('temp_c', 'vib_rms', 'spindle_load')),
    value REAL NOT NULL
        CHECK (value BETWEEN -273.15 AND 5000),
    PRIMARY KEY (sensor_id, metric)
) STRICT;

-- Valid first record
INSERT INTO t2 VALUES (1, 'temp_c', 41.5);

-- Test 1: Duplicate composite primary key
-- Run separately
INSERT INTO t2 VALUES (1, 'temp_c', 42.0);

-- Test 2: Infinity / overflow
-- Run separately
INSERT INTO t2 VALUES (2, 'temp_c', 9e999);

-- Test 3: Plausible but wrong vibration value
-- Run separately
INSERT INTO t2 VALUES (3, 'vib_rms', 4999);

-- Test 4: Empty metric
-- Run separately
INSERT INTO t2 VALUES (4, '', 20);