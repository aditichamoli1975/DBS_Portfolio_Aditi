-- Reporting-table exercise follows the official HSBI Databases Module 5 task.
-- Source: https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/05-normalization-vs-denormalization.md
-- The explicit schema and date index below are the portfolio implementation.
-- Build a disposable read model from the normalized operational tables.
-- The date index supports the date-filtered report query used in benchmark.py.
DROP TABLE IF EXISTS report_jobpart;

CREATE TABLE report_jobpart (
    job_id INTEGER NOT NULL,
    machine_id TEXT NOT NULL,
    site TEXT NOT NULL,
    technician TEXT NOT NULL,
    part_no TEXT NOT NULL,
    part_price REAL NOT NULL,
    done_on TEXT NOT NULL
);

INSERT INTO report_jobpart (
    job_id, machine_id, site, technician, part_no, part_price, done_on
)
SELECT
    job.job_id,
    machine.machine_id,
    machine.site,
    job.technician,
    job_part.part_no,
    part.part_price,
    job.done_on
FROM job
JOIN machine
    ON machine.machine_id = job.machine_id
JOIN job_part
    ON job_part.job_id = job.job_id
JOIN part
    ON part.part_no = job_part.part_no;

CREATE INDEX ix_report_done_on
    ON report_jobpart (done_on);
