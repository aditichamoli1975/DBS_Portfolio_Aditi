-- Portfolio acceptance tests for the constraint behaviours in the official HSBI Databases Module 4 task.
-- Course requirements: https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/04-integrity-constraints-and-triggers.md
-- Module 4 acceptance exercise: compare permissive storage with database rules.
-- Run in the sqlite3 shell. Each deliberately failing INSERT should be tested
-- separately so its error can be read without obscuring later test cases.

PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS permissive_reading;
DROP TABLE IF EXISTS constrained_reading;
DROP TABLE IF EXISTS nullable_check_case;

CREATE TABLE permissive_reading (
    sensor_id,
    metric,
    value
);

INSERT INTO permissive_reading VALUES
    (1, 'temp_c', 9000),
    (1, 'temp_c', 'hot'),
    (2, 'unknown_metric', -500);

SELECT rowid, sensor_id, metric, value, typeof(value) AS stored_type
FROM permissive_reading;

CREATE TABLE constrained_reading (
    sensor_id INTEGER NOT NULL,
    metric TEXT NOT NULL
        CHECK (metric IN ('temp_c', 'vib_rms', 'spindle_load')),
    value REAL NOT NULL
        CHECK (value BETWEEN -273.15 AND 5000),
    PRIMARY KEY (sensor_id, metric)
) STRICT;

-- Expected rejection: the numeric value is outside the permitted range.
INSERT INTO constrained_reading VALUES (1, 'temp_c', 9000);

-- Expected rejection: STRICT REAL cannot store arbitrary text.
INSERT INTO constrained_reading VALUES (1, 'temp_c', 'hot');

-- Expected rejection: metric is outside the declared domain.
INSERT INTO constrained_reading VALUES (2, 'unknown_metric', 25);

-- Expected rejection: sensor_id is mandatory.
INSERT INTO constrained_reading VALUES (NULL, 'temp_c', 41.5);

-- Expected success: a numeric text value can be losslessly converted to REAL.
INSERT INTO constrained_reading VALUES (3, 'temp_c', '41.5');
SELECT sensor_id, metric, value, typeof(value)
FROM constrained_reading;

-- CHECK expressions do not reject NULL by themselves. This table makes that
-- distinction visible; NOT NULL is a separate rule.
CREATE TABLE nullable_check_case (value REAL CHECK (value > 0));
INSERT INTO nullable_check_case VALUES (NULL);
SELECT value, value IS NULL AS is_null
FROM nullable_check_case;
