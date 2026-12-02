-- Module 2, Task 1: inspect the relationships represented by the legacy data.
-- The fixture and task are specified in the official course module.
.headers on
.mode column
.timer on

.print 'Parts listed on each maintenance job'
SELECT
    job_id,
    parts_used,
    CASE
        WHEN parts_used IS NULL THEN 0
        ELSE LENGTH(parts_used) - LENGTH(REPLACE(parts_used, ',', '')) + 1
    END AS listed_part_count
FROM maint_job
ORDER BY job_id;

.print 'Jobs associated with each machine name'
SELECT machine_name, COUNT(*) AS job_count
FROM maint_job
GROUP BY machine_name
ORDER BY machine_name;

.print 'Does machine_name uniquely identify every machine row?'
SELECT
    COUNT(*) AS total_machine_rows,
    COUNT(DISTINCT machine_name) AS unique_machine_names
FROM machine;

.print 'Does serial_no uniquely identify every machine row?'
SELECT
    COUNT(*) AS total_machine_rows,
    COUNT(DISTINCT serial_no) AS unique_serial_numbers
FROM machine;

.print 'How many jobs are attributed to each technician name?'
SELECT technician, COUNT(*) AS job_count
FROM maint_job
GROUP BY technician
ORDER BY technician;

.print 'Are part numbers unique in the legacy part table?'
SELECT
    COUNT(*) AS total_part_rows,
    COUNT(DISTINCT part_no) AS distinct_part_numbers
FROM part;
