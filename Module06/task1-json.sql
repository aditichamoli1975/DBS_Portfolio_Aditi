-- Task 1: JSON metadata in SQLite
-- Run in a SQLite version with JSON functions enabled.

DROP TABLE IF EXISTS device;
CREATE TABLE device (
    device_id INTEGER PRIMARY KEY,
    name      TEXT NOT NULL,
    meta      TEXT NOT NULL CHECK (json_valid(meta))
) STRICT;

INSERT INTO device(name, meta) VALUES
('cnc-01', '{"vendor":"Siemens","firmware":"4.2","calibrated":"2026-01-10"}'),
('cnc-02', '{"vendor":"Fanuc","firmware":"3.9"}'),
('molder-07', '{"vendor":"Arburg","firmware":"8.1","calibrated":"2025-11-02","nozzle_mm":2.5}');

-- Extract a scalar path.
SELECT name, json_extract(meta, '$.vendor') AS vendor
FROM device
ORDER BY name;

-- Turn JSON object properties into rows.
SELECT d.name, j.key, j.value
FROM device AS d, json_each(d.meta) AS j
WHERE d.name = 'cnc-01';

-- Index the exact expression used by the predicate.
CREATE INDEX ix_device_vendor
ON device(json_extract(meta, '$.vendor'));

EXPLAIN QUERY PLAN
SELECT name FROM device
WHERE json_extract(meta, '$.vendor') = 'Fanuc';

-- Compare: this expression is different and may not use the expression index.
EXPLAIN QUERY PLAN
SELECT name FROM device
WHERE meta ->> '$.vendor' = 'Fanuc';
