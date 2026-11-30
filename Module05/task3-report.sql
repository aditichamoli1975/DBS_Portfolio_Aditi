DROP TABLE IF EXISTS report_jobpart;

CREATE TABLE report_jobpart AS
SELECT
    j.job_id,
    m.machine_id,
    m.site,
    j.technician,
    jp.part_no,
    p.part_price,
    j.done_on
FROM job j
JOIN machine m ON j.machine_id = m.machine_id
JOIN job_part jp ON j.job_id = jp.job_id
JOIN part p ON jp.part_no = p.part_no;

CREATE INDEX ix_report_done_on
ON report_jobpart(done_on);
