# Module 2 — Maintenance Database ER Audit

## Purpose

The source schema is intentionally weak. The audit reconstructs the intended entities and relationships, then checks whether the stored rows support those assumptions. The database is recreated by [setup_legacy.py](setup_legacy.py); it is generated locally and must not be committed.

## Reconstructed model

| Entity | Key and attributes | Relationship |
|---|---|---|
| Machine | machine_name (candidate natural key), serial_no (candidate natural key), installed | One machine can have many maintenance jobs |
| MaintenanceJob | job_id, machine_name, technician, parts_used | Each job should reference one machine and one technician |
| Technician | technician_id (missing in legacy schema), name | One technician can perform many jobs |
| Part | part_no, description, unit_price | A part can appear in many jobs |
| JobPart | job_id + part_no (composite key) | Resolves the job/part many-to-many relationship |

The legacy schema stores machine and technician names as free text and stores a list of part numbers in one column. The repaired design should use stable identifiers and foreign keys.

## Cardinality evidence

The saved [Task 1 results](task1_results.txt) show four maintenance jobs. The jobs refer to three machine names: cnc-01 appears twice, cnc-02 once, and cnc-05 once. The machine table contains four rows and four distinct names in the supplied sample. The part table contains four rows but only three distinct part numbers, so part_no is not unique in the legacy data.

The job/part relationship is many-to-many. Job 1 contains two part numbers in one text field, while other jobs contain one or no part. A junction table is needed so each job/part association is represented as its own row.

## Integrity defects demonstrated

1. **Orphan job:** job 3 references cnc-05, which is not present in the machine table. A foreign key would reject this reference.
2. **Duplicate part number:** P-1003 appears twice. A primary or unique key on part_no would reject the duplicate.
3. **Price stored as text:** comparing unit_price as text gives a different result from a numeric comparison. The string '9.90' sorts after '15' even though 9.90 is numerically less than 15.
4. **Invalid installation date:** the machine named RANDOM-NAME stores 'unknown' instead of a valid date.
5. **Comma-separated relationship:** joining maint_job.parts_used directly to part.part_no drops job 1 because the field contains two identifiers separated by a comma.

## Rebuild and inspect

Run:

    uv run python Module02/setup_legacy.py

Then open the database and run the SQL files in the SQLite shell:

    sqlite3 Module02/legacy.db
    .read Module02/task1_cardinality.sql
    .read Module02/task2_defects.sql

The SQL files contain SQLite shell dot-commands as well as SQL, so run them in the sqlite3 shell rather than passing them to Python executescript.

## Repair direction

- Give Machine, Technician, MaintenanceJob and Part explicit primary keys.
- Keep serial_no and part_no unique where the business rules require it.
- Store dates as validated date values and prices as numeric values.
- Replace parts_used with JobPart(job_id, part_no, quantity).
- Add foreign keys from MaintenanceJob to Machine/Technician and from JobPart to MaintenanceJob/Part.
- Keep application validation (Pydantic) and database constraints (SQLAlchemy/DDL) consistent.

The executable contract is in [contract.py](contract.py), and the alternative EER inheritance designs are in [task4_inheritance.sql](task4_inheritance.sql).
