-- Supplementary three-row JSON warm-up for the Module 6 storage block.
-- The main JSON benchmark is Module06b/json_bench.py.
-- Course context: https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/06b-polyglot-persistence.md

DROP TABLE IF EXISTS device;

CREATE TABLE device (
    device_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    meta TEXT NOT NULL CHECK (json_valid(meta))
) STRICT;

INSERT INTO device (name, meta) VALUES
    ('cnc-01', '{"vendor":"Siemens","firmware":"4.2","calibrated":"2026-01-10"}'),
    ('cnc-02', '{"vendor":"Fanuc","firmware":"3.9"}'),
    ('molder-07', '{"vendor":"Arburg","firmware":"8.1","calibrated":"2025-11-02","nozzle_mm":2.5}');

.print 'One selected scalar from each JSON document'
SELECT name, json_extract(meta, '$.vendor') AS vendor
FROM device
ORDER BY name;

.print 'Expand the properties of one document into key/value rows'
SELECT device.name, property.key, property.value
FROM device
JOIN json_each(device.meta) AS property
WHERE device.name = 'cnc-01';

CREATE INDEX ix_device_vendor
ON device(json_extract(meta, '$.vendor'));

.print 'The indexed expression'
EXPLAIN QUERY PLAN
SELECT name
FROM device
WHERE json_extract(meta, '$.vendor') = 'Fanuc';

.print 'A related expression that does not match the index definition'
EXPLAIN QUERY PLAN
SELECT name
FROM device
WHERE meta ->> '$.vendor' = 'Fanuc';
