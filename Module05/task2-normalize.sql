-- Decomposition exercise from the official HSBI Databases Module 5 materials.
-- Source: https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/05-normalization-vs-denormalization.md
-- This script is retained as the assigned SQL exercise.
PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS job_part;
DROP TABLE IF EXISTS job;
DROP TABLE IF EXISTS part;
DROP TABLE IF EXISTS machine;

CREATE TABLE machine (
    machine_id TEXT PRIMARY KEY,
    site TEXT NOT NULL
);

CREATE TABLE part (
    part_no TEXT PRIMARY KEY,
    part_price REAL NOT NULL
);

CREATE TABLE job (
    job_id INTEGER PRIMARY KEY,
    machine_id TEXT NOT NULL REFERENCES machine(machine_id),
    technician TEXT NOT NULL,
    done_on TEXT NOT NULL
);

CREATE TABLE job_part (
    job_id INTEGER NOT NULL REFERENCES job(job_id),
    part_no TEXT NOT NULL REFERENCES part(part_no),
    PRIMARY KEY (job_id, part_no)
);

INSERT INTO machine
SELECT DISTINCT machine_id, site FROM flat_jobpart;

INSERT INTO part
SELECT DISTINCT part_no, CAST(part_price AS REAL) FROM flat_jobpart;

INSERT INTO job
SELECT DISTINCT job_id, machine_id, technician, done_on FROM flat_jobpart;

INSERT INTO job_part
SELECT DISTINCT job_id, part_no FROM flat_jobpart;
