-- Module 2, Task 2: query the defects in the legacy schema.
-- Run in sqlite3 because this file uses shell dot-commands.
.headers on
.mode column
.timer on

.print 'Orphan jobs: machine names with no matching machine row'
SELECT
    job.job_id,
    job.machine_name
FROM maint_job AS job
LEFT JOIN machine
    ON machine.machine_name = job.machine_name
WHERE machine.machine_name IS NULL
ORDER BY job.job_id;

.print 'Repeated part numbers: a natural key is not protected'
SELECT part_no, COUNT(*) AS occurrences
FROM part
GROUP BY part_no
HAVING COUNT(*) > 1
ORDER BY part_no;

.print 'Text comparison: values are ordered as strings'
SELECT part_no, unit_price
FROM part
WHERE unit_price < '15'
ORDER BY part_no;

.print 'Numeric comparison: cast the stored text before comparing'
SELECT part_no, unit_price
FROM part
WHERE CAST(unit_price AS REAL) < 15
ORDER BY part_no;

.print 'Installation values that do not match the YYYY-MM-DD pattern'
SELECT machine_name, installed
FROM machine
WHERE installed NOT GLOB
    '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]';

.print 'A comma-separated list is not a relational many-to-many link'
SELECT
    job.job_id,
    job.parts_used,
    part.description
FROM maint_job AS job
JOIN part
    ON part.part_no = job.parts_used
ORDER BY job.job_id;

.print 'The final join only matches rows where parts_used contains one part number exactly.'
