-- Additional constraint edge cases for Module 4.
-- Execute each failing statement separately in the sqlite3 shell.

DROP TABLE IF EXISTS constraint_edge_case;

CREATE TABLE constraint_edge_case (
    sensor_id INTEGER NOT NULL,
    metric TEXT NOT NULL
        CHECK (metric IN ('temp_c', 'vib_rms', 'spindle_load')),
    value REAL NOT NULL
        CHECK (value BETWEEN -273.15 AND 5000),
    PRIMARY KEY (sensor_id, metric)
) STRICT;

INSERT INTO constraint_edge_case VALUES (1, 'temp_c', 22.0);

-- Duplicate natural/composite key: expected to fail.
INSERT INTO constraint_edge_case VALUES (1, 'temp_c', 23.0);

-- Numeric overflow becomes infinity and should fail the upper bound.
INSERT INTO constraint_edge_case VALUES (2, 'temp_c', 9e999);

-- This value is inside the broad numeric CHECK and may be accepted, even
-- though it is not a plausible vibration reading. That is a domain-rule gap,
-- not a failure of SQLite's CHECK implementation.
INSERT INTO constraint_edge_case VALUES (3, 'vib_rms', 4999);

-- Empty text is not NULL; the metric CHECK should reject it.
INSERT INTO constraint_edge_case VALUES (4, '', 20.0);
