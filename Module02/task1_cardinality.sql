-- Task 1: prove the cardinalities with counts, not guesses
.headers on
.mode column
.timer on

-- m:n hiding in a text column: how many parts does each job list?
SELECT job_id, parts_used,
       CASE WHEN parts_used IS NULL THEN 0
            ELSE LENGTH(parts_used) - LENGTH(REPLACE(parts_used, ',', '')) + 1
       END AS n_parts
FROM maint_job;

-- 1:n  Machine -> Job : jobs per machine name (a machine has many jobs)
SELECT machine_name, COUNT(*) AS n_jobs
FROM maint_job
GROUP BY machine_name;

-- Is machine_name really unique? (candidate key test)
SELECT COUNT(*) AS rows_, COUNT(DISTINCT machine_name) AS distinct_names
FROM machine;

-- Is serial_no unique? (better natural key candidate)
SELECT COUNT(*) AS rows_, COUNT(DISTINCT serial_no) AS distinct_serials
FROM machine;

-- Technician is only a name here: distinct technicians and jobs each did
SELECT technician, COUNT(*) AS n_jobs
FROM maint_job
GROUP BY technician;

-- Is part_no a key? (rows vs distinct)
SELECT COUNT(*) AS rows_, COUNT(DISTINCT part_no) AS distinct_part_nos
FROM part;
