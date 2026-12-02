# Module 2 — Maintenance Database ER Audit

## Purpose

The source schema is intentionally weak. This audit reconstructs the intended entities and relationships, then checks whether the stored rows support those assumptions. The database is recreated by [setup_legacy.py](setup_legacy.py), which now reproduces the schema and sample rows in the official HSBI Module 2 instructions exactly. The generated database is local and must not be committed.

## Reconstructed model

| Entity | Attributes represented in the legacy fixture | Relationship |
|---|---|---|
| Machine | machine_name, serial_no, site, installed | One machine can have many maintenance jobs |
| MaintenanceJob | job_id, machine_name, technician, done_on, parts_used | Each job should reference one machine and one technician |
| Technician | technician (free-text name; no separate table) | One technician can perform many jobs |
| Part | part_no, description, unit_price | A part can appear in many jobs |
| JobPart | Not present; implied by parts_used | Resolves the job/part many-to-many relationship |

The legacy schema stores machine and technician names as free text and stores a list of part numbers in one column. The repaired design should use stable identifiers and foreign keys.

## Cardinality and integrity observations

The official fixture contains four machine rows, four part rows, and four maintenance-job rows. The machine table has four distinct names. The maintenance jobs refer to three distinct machine names: cnc-01 appears twice, cnc-02 once, and cnc-05 once. The last reference is orphaned because cnc-05 is not in the machine table.

The part table contains four rows but only three distinct part numbers, because P-1003 is duplicated. Job 1 contains two part numbers in one text field, while job 2 and job 3 contain one each and job 4 has NULL. This is a many-to-many relationship stored as a comma-separated attribute rather than as rows in a junction table.

## Integrity defects demonstrated

1. **Orphan job:** job 3 references cnc-05, which is not present in the machine table. A foreign key would reject this reference.
2. **Duplicate part number:** P-1003 appears twice. A primary or unique key on part_no would reject the duplicate.
3. **Price stored as text:** unit_price is TEXT. Text comparisons can disagree with numeric comparisons.
4. **Invalid installation date:** the machine named RANDOM-NAME stores 'unknown' instead of a valid date.
5. **Comma-separated relationship:** parts_used stores multiple identifiers in one field, violating atomic-value design and making joins awkward.

## Rebuild and inspect

Run:

    uv run python Module02/setup_legacy.py

Then open the database and run the SQL files in the SQLite shell:

    sqlite3 Module02/legacy.db
    .read Module02/task1_cardinality.sql
    .read Module02/task2_defects.sql

The SQL files contain SQLite shell dot-commands as well as SQL, so run them in the sqlite3 shell rather than passing them to Python executescript.

The checked-in result files were created against an earlier portfolio fixture and must be treated as reference material until the SQL is rerun against this corrected official fixture. Replace them only with output you actually generated.

## Repair direction

- Give Machine, Technician, MaintenanceJob and Part explicit primary keys.
- Keep serial_no and part_no unique where the business rules require it.
- Store dates as validated date values and prices as numeric values.
- Replace parts_used with JobPart(job_id, part_no, quantity).
- Add foreign keys from MaintenanceJob to Machine/Technician and from JobPart to MaintenanceJob/Part.
- Keep application validation (Pydantic) and database constraints (SQLAlchemy/DDL) consistent.

The executable contract is in [contract.py](contract.py), and the alternative EER inheritance designs are in [task4_inheritance.sql](task4_inheritance.sql).

## Course source

The fixture and exercise are from the [official HSBI Databases Module 2 instructions](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/02-data-contracts-and-legacy-schemas.md).
