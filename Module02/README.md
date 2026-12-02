# Module 2 — Data Contracts & Reading Legacy Schemas (ERD Audits)

This module follows the course block on data contracts and legacy-schema audits. It documents practical work on reconstructing an ER model, cardinality, integrity defects, application/database contracts, schema repair, and EER inheritance.

The practical exercises use a deliberately flawed maintenance database consisting of machines, maintenance jobs, technicians, and spare parts. Rebuild the local fixture with [setup_legacy.py](setup_legacy.py); the generated database is excluded from Git.

## Learning Goals

This module covers the following topics:

- Relational database design and cardinality.
- Database integrity and identification of data defects.
- Application-level validation and database constraints.
- EER generalization and inheritance.

---

## Rebuild the legacy database

From the repository root, run:

~~~powershell
uv run python Module02/setup_legacy.py
~~~

Then open Module02/legacy.db with sqlite3 and run the SQL files using .read. They include SQLite shell dot-commands as well as SQL, so they should be executed in the shell.

The full entity/cardinality analysis is in [er-audit.md](er-audit.md), and the [study log](study-log.md) is the place for your own references, ER examples, AI verification and pod discussion.

## Task 1 – Cardinality Analysis

This task investigates the relationships and cardinalities within the maintenance database.

The analysis includes:

- Number of parts used in each maintenance job.
- One-to-many relationship between machines and maintenance jobs.
- Candidate key tests for machine names and serial numbers.
- Number of jobs performed by each technician.
- Candidate key analysis for part numbers.

**Task 1 Files:**

- [Task 1 – SQL Queries](task1_cardinality.sql)
- [Task 1 – Query Results](task1_results.txt)

---

## Task 2 – Database Integrity Defects

This task identifies and demonstrates integrity problems in the original maintenance database.

The identified defects include:

- Orphan maintenance jobs.
- Duplicate part numbers.
- Unit prices stored as text instead of numeric values.
- Invalid installation dates.
- Many-to-many relationships incorrectly represented using comma-separated values.

**Task 2 Files:**

- [Task 2 – SQL Queries](task2_defects.sql)
- [Task 2 – Query Results](task2_results.txt)

---

## Task 3 – Data Contract and Schema Repair

This task implements a repaired database schema and application-level data validation.

The implementation uses:

- Pydantic models for data validation.
- SQLAlchemy for database table definitions.
- Primary keys and foreign keys.
- Unique constraints.
- DATE and NUMERIC data types.
- A junction table to represent many-to-many relationships.

The validation demo tests invalid dates, serial numbers without the required prefix, and non-positive prices. The corrected schema has separate Machine, Technician, MaintenanceJob, Part and JobPart tables; both machine and technician references are enforced by foreign keys.

**Task 3 Files:**

- [Task 3 – Python Implementation](contract.py)
- [Task 3 – Generated Database DDL](contract_ddl.txt)
- [Contract smoke tests](test_contract.py)

---

## Task 4 – EER Inheritance

This task explores EER generalization by specializing the Machine entity into two subtypes:

- CNC Mill
- Injection Molder

Two alternative relational designs are compared:

1. A single relation uses a discriminator and a CHECK constraint to enforce a complete, disjoint choice of subtype.
2. A supertype plus subtype relations uses composite foreign keys to enforce type compatibility. The SQL also demonstrates that this design does not, by itself, prevent a supertype row from having no subtype row; a completeness check is therefore required at the application/transaction boundary.

**Task 4 Files:**

- [Task 4 – SQL Implementation](task4_inheritance.sql)
- [Task 4 – Query Results](task4_results.txt)

---

## ER Diagram

The following diagram illustrates the structure of the maintenance database and the relationships between its entities.


```mermaid
erDiagram
    MACHINE ||--o{ MAINT_JOB : services
    TECHNICIAN ||--o{ MAINT_JOB : performs
    MAINT_JOB ||--o{ JOB_PART : uses
    PART ||--o{ JOB_PART : included_in

    MACHINE {
        int machine_id PK
        string serial_no UK
        string machine_name
        string site
        date installed
    }

    TECHNICIAN {
        int technician_id PK
        string name
    }

    MAINT_JOB {
        int job_id PK
        int machine_id FK
        int technician_id FK
        date done_on
    }

    PART {
        string part_no PK
        string description
        decimal unit_price
    }

    JOB_PART {
        int job_id PK
        string part_no PK
    }
```


**Diagram source:** [er_diagram.mmd](er_diagram.mmd). The entity set and intended relationships are reconstructed from the course's legacy-schema exercise.

---

## Reflection

[Reflection 2](../Reflections/ref02.md)

## How this exercise fits the portfolio

The maintenance schema is a separate teaching case from the WeatherSense sensor application. I keep it because it makes asset ownership, work history and spare-part usage easier to reason about than forcing every course topic into one dataset. The useful connection is at the data-modelling level: both cases need stable identifiers, explicit relationships and validation at the database boundary.

My design question here is: **which facts belong to an entity, and which facts describe a relationship?** In particular, the JOB_PART junction table represents the many-to-many relationship between jobs and parts. The repaired contract makes the assumptions executable through keys and constraints instead of leaving them only in prose. The EER alternatives are compared as design options; the portfolio does not claim that one mapping is universally best.

The maintenance data and defects are exercise fixtures. Before submission, I will add a short note explaining one modelling decision I would keep or change, based on the schema and tests I actually ran.

## Contract review checklist

When evaluating the repaired schema, review the application and database layers separately:

- Pydantic checks incoming values and produces useful validation errors before persistence.
- SQLAlchemy metadata describes the relational structure; inspect the emitted DDL rather than assuming the Python model guarantees the deployed schema.
- Primary keys identify rows, UNIQUE constraints protect candidate keys, and foreign keys protect references.
- The JOB_PART junction table gives the many-to-many relationship its own relational representation. Its composite key prevents the same part being attached to the same job twice.
- DATE and NUMERIC declarations communicate intended types, but SQLite's type-affinity rules are not identical to a strict server database. Test the actual SQLite constraints and stored values.
- A valid application object is not proof that the database rejects invalid direct SQL. Include at least one negative database-level test for each important constraint.

Keep the ER model, Python validation rules, SQLAlchemy metadata and generated DDL aligned. If one changes, update the others and rerun the contract tests. Record any intentional difference explicitly.

## Course source and evidence status

The legacy database, ER audit, cardinality, defect and EER tasks are based on the [official HSBI Databases Module 2 instructions](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/02-data-contracts-and-legacy-schemas.md). The saved SQL outputs are deterministic fixture references until rerun locally. Personal study-log entries and pod discussion must describe activities that actually happened.
