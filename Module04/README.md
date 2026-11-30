# Module 04 — Data Integrity, Constraints & Edge Triggers

## Overview

This module explores how database constraints protect data integrity and how SQLite triggers automate actions in an industrial sensor database.

The exercises cover constraint enforcement, foreign keys, STRICT tables, generated columns, UPSERT operations, automatic alarm generation, audit logging, and read-only database access.

## Files and Documentation

| File | Description |
|---|---|
| [setup.sql](./setup.sql) | Creates the initial database schema |
| [task-a-acceptance.sql](./task-a-acceptance.sql) | Constraint acceptance and rejection tests |
| [task-a-acceptance-output.txt](./task-a-acceptance-output.txt) | Task A test results |
| [task-a-followup.sql](./task-a-followup.sql) | Additional constraint tests |
| [task1_results.txt](./task1_results.txt) | Constraint test results |
| [foreign_key_results.txt](./foreign_key_results.txt) | Foreign key enforcement results |
| [ingest.py](./ingest.py) | CSV ingestion using UPSERT |
| [readings.csv](./readings.csv) | Sample sensor readings |
| [task2_results.txt](./task2_results.txt) | UPSERT test results |
| [apply_triggers.py](./apply_triggers.py) | Applies trigger definitions |
| [task3-triggers.sql](./task3-triggers.sql) | Alarm and audit trigger definitions |
| [test_triggers.py](./test_triggers.py) | Tests alarm generation and audit logging |
| [trigger_cost.py](./trigger_cost.py) | Measures trigger performance |
| [task3-performance.txt](./task3-performance.txt) | Trigger performance results |
| [task3_results.txt](./task3_results.txt) | Trigger test results |
| [task4-access.py](./task4-access.py) | Creates the machine health view and tests read-only access |
| [task4-access-notes.txt](./task4-access-notes.txt) | SQLite access control and PostgreSQL comparison |
| [integrity-notes.md](./integrity-notes.md) | Integrity observations |
| [multi_update_test.py](./multi_update_test.py) | Multi-row UPDATE trigger test |
| [trigger_demo.py](./trigger_demo.py) | Trigger demonstration |
| [upsert_demo.py](./upsert_demo.py) | UPSERT demonstration |

## Key Results

### 1. Constraints and Data Integrity

The database schema uses PRIMARY KEY, NOT NULL, UNIQUE, CHECK, FOREIGN KEY, and STRICT constraints.

Tests demonstrated that:

- A reading value of 9000 was rejected by CHECK.
- The text value 'hot' was rejected by the STRICT table.
- An invalid sensor reference was rejected by foreign key enforcement.
- A duplicate machine and metric combination was rejected by UNIQUE.
- The generated energy_j column calculated value multiplied by interval_s.

### 2. UPSERT and CSV Ingestion

The ingestion script reads sensor measurements from readings.csv and inserts them using executemany() and UPSERT.

A unique index on (sensor_id, ts) prevents duplicate readings for the same sensor and timestamp.

The script was executed twice. The total number of reading records remained 4, demonstrating that repeated ingestion did not create duplicate records.

### 3. Triggers: Alarm and Audit Logging

The trg_vib_alarm trigger automatically creates an alarm when a vibration reading exceeds 2.0 mm/s.

A test reading of 2.7 mm/s generated an alarm with the reason:

`vibration over 2.0 mm/s`

The trg_reading_audit trigger records changes to reading values. Updating a reading from 2.7 to 1.4 generated an audit record containing both values.

### 4. Trigger Performance

A benchmark with 10,000 inserted rows compared insertion performance with and without an alarm trigger.

| Test | Execution time |
|---|---:|
| Without trigger | 0.006617 seconds |
| With trigger | 0.020664 seconds |

Measured overhead: approximately 212.28%.

The benchmark used an isolated in-memory SQLite database.

### 5. Views and Read-Only Access

The machine_health view provides aggregated machine information, including machine ID, metric, peak reading value, and number of readings.

A read-only SQLite connection using mode=ro successfully executed SELECT queries but rejected DELETE operations with:

`attempt to write a readonly database`

This demonstrates how read-only connections and views can support restricted data access.

## Reflection

The exercises demonstrated that database constraints prevent invalid data from entering the database and that triggers can automate alarm generation and audit logging.

An important lesson was that foreign key enforcement must be enabled separately for each SQLite connection. The exercises also showed that triggers introduce additional execution overhead and that read-only connections can restrict database modifications.

## Notes

The performance benchmark was conducted using an isolated in-memory database. The read-only access test used SQLite's mode=ro connection option rather than operating-system file permissions.
