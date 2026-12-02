# Module 2 — Data Contracts & Reading Legacy Schemas (ERD Audits)

This module follows the course block on data contracts and legacy-schema audits. It documents practical work on reconstructing an ER model, cardinality, integrity defects, application/database contracts, schema repair, and EER inheritance.

The practical exercises use the deliberately flawed maintenance database from the official course instructions. Rebuild the local fixture with [setup_legacy.py](setup_legacy.py); it includes the official machine `site` and maintenance-job `done_on` attributes and the official sample rows. The generated database is excluded from Git.

## Learning goals

- Relational database design and cardinality.
- Database integrity and identification of data defects.
- Application-level validation and database constraints.
- EER generalization and inheritance.

## Rebuild the legacy database

From the repository root, run:

```powershell
uv run python Module02/setup_legacy.py
```

Then open `Module02/legacy.db` with sqlite3 and run the SQL files using `.read`. They include SQLite shell dot-commands as well as SQL, so they should be executed in the shell.

The full entity/cardinality analysis is in [er-audit.md](er-audit.md), and the [study log](study-log.md) is the place for your own references, ER examples, AI verification and pod discussion.

## Task 1 — Cardinality analysis

This task investigates the relationships and cardinalities within the maintenance database:

- Number of parts used in each maintenance job.
- One-to-many relationship between machines and maintenance jobs.
- Candidate key tests for machine names and serial numbers.
- Number of jobs performed by each technician.
- Candidate key analysis for part numbers.

**Task 1 files:** [SQL queries](task1_cardinality.sql) · [saved query output](task1_results.txt)

## Task 2 — Database integrity defects

The exercise identifies orphan maintenance jobs, duplicate part numbers, prices stored as text, invalid installation dates, and many-to-many relationships represented with comma-separated values.

**Task 2 files:** [SQL queries](task2_defects.sql) · [saved query output](task2_results.txt)

**Output status:** the checked-in Task 1 and Task 2 result files were produced against an earlier portfolio fixture. Treat them as reference material only until you rerun the SQL against the corrected official fixture and save your own output. Do not describe the old files as fresh local evidence.

## Task 3 — Data contract and schema repair

The implementation uses Pydantic for input validation and SQLAlchemy for database table definitions, including primary keys, foreign keys, unique constraints, date and numeric types, and a junction table for the many-to-many relationship.

Files: [Python implementation](contract.py) · [generated DDL](contract_ddl.txt) · [contract smoke tests](test_contract.py)

## Task 4 — EER inheritance

The task explores EER generalization by specializing Machine into CNC Mill and Injection Molder. Two alternative relational designs are compared: a discriminator plus CHECK constraint, and a supertype with subtype relations. The second design also discusses how subtype completeness must be enforced.

Files: [SQL implementation](task4_inheritance.sql) · [saved query output](task4_results.txt)

## ER diagram

The diagram source is [er_diagram.mmd](er_diagram.mmd). It represents the reconstructed intended entities and relationships, including the machine site and maintenance-job completion date fields.

## Reflection

[Reflection 2](../Reflections/ref02.md)

## How this exercise fits the portfolio

The maintenance schema is a separate teaching case from the WeatherSense sensor application. I keep it because it makes asset ownership, work history and spare-part usage easier to reason about than forcing every course topic into one dataset. The useful connection is at the data-modelling level: both cases need stable identifiers, explicit relationships and validation at the database boundary.

The maintenance data and defects are exercise fixtures, not observations from a real facility. Personal study-log entries and pod discussion must describe activities that actually happened.

## Course source

The legacy database, ER audit, cardinality, defect and EER tasks are based on the [official HSBI Databases Module 2 instructions](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/02-data-contracts-and-legacy-schemas.md).
