-- Module 04 - Task A: Acceptance Test
-- Data integrity comparison

PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS unconstrained;
DROP TABLE IF EXISTS constrained;
DROP TABLE IF EXISTS null_check_demo;

-- 1. Unconstrained table
CREATE TABLE unconstrained (
    sensor_id INTEGER,
    metric TEXT,
    value REAL
);

-- Insert three invalid records
INSERT INTO unconstrained VALUES
    (1, 'temp_c', 9000),
    (1, 'temp_c', 'hot'),
    (2, 'bogus', -500);

-- Display accepted records
SELECT
    rowid,
    sensor_id,
    metric,
    value,
    typeof(value) AS value_type
FROM unconstrained;

-- 2. Constrained table
CREATE TABLE constrained (
    sensor_id INTEGER NOT NULL,
    metric TEXT NOT NULL
        CHECK (metric IN ('temp_c', 'vib_rms', 'spindle_load')),
    value REAL NOT NULL
        CHECK (value BETWEEN -273.15 AND 5000),
    PRIMARY KEY (sensor_id, metric)
) STRICT;

-- Test 1: CHECK constraint
INSERT INTO constrained VALUES (1, 'temp_c', 9000);

-- Test 2: STRICT type enforcement
INSERT INTO constrained VALUES (1, 'temp_c', 'hot');

-- Test 3: CHECK on metric
INSERT INTO constrained VALUES (2, 'bogus', -500);

-- Test 4: NOT NULL
INSERT INTO constrained VALUES (NULL, 'temp_c', 20);

-- Test 5: STRICT integer type
INSERT INTO constrained VALUES ('one', 'temp_c', 20);

-- Valid record
INSERT INTO constrained VALUES (3, 'temp_c', 41.5);

SELECT * FROM constrained;

-- 3. CHECK and NULL behavior
CREATE TABLE null_check_demo (
    value REAL CHECK (value BETWEEN -273.15 AND 5000)
) STRICT;

INSERT INTO null_check_demo VALUES (NULL);

SELECT
    COUNT(*) AS total_rows,
    COUNT(value) AS non_null_values
FROM null_check_demo;