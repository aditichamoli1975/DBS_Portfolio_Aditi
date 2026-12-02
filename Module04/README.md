# Module 4 — Integrity Rules, Replay-Safe Ingestion and Triggers

This module uses a small industrial-sensor database to examine which rules should be enforced by the database rather than left to one application script. The central ideas are constraints, foreign-key enforcement, replay-safe ingestion, trigger side effects and the limits of access control in an embedded database.

## Rebuild and run

From the repository root in PowerShell:

```powershell
uv run python Module04/setup_db.py
uv run python Module04/ingest.py
uv run python Module04/ingest.py
uv run python Module04/acceptance_tests.py
uv run python Module04/foreign_key_test.py
uv run python Module04/apply_triggers.py
uv run python Module04/test_triggers.py
uv run python Module04/trigger_cost.py
uv run python Module04/task4-access.py
```

The first command recreates the edge database. The ingestion command is deliberately run twice to test the unique sensor/timestamp key and UPSERT. The two test scripts execute each constraint and foreign-key case independently and print the actual SQLite error for rejected statements. The trigger test checks alarm and audit records. The benchmark uses an in-memory fixture so its trigger comparison does not depend on rows left in edge.db.

## Task A — Constraint acceptance

- [task-a-acceptance.sql](task-a-acceptance.sql) is the original SQLite-shell exercise comparing permissive storage with a STRICT constrained table.
- [acceptance_tests.py](acceptance_tests.py) runs the acceptance cases independently, captures the actual SQLite exception for each rejected insert, and checks the permitted numeric conversion and CHECK/NULL distinction.
- [foreign_key_test.py](foreign_key_test.py) compares a missing-reference insert with foreign-key enforcement OFF and ON, using separate connections.
- [task-a-followup.sql](task-a-followup.sql) explores duplicate keys, numeric overflow and the difference between a broad numeric CHECK and a domain-specific rule.
- [task-a-acceptance-output.txt](task-a-acceptance-output.txt) and [foreign_key_results.txt](foreign_key_results.txt) are still placeholders until you run the scripts on your computer.

The Python test scripts make the expected cases reproducible, but their output in GitHub Actions is not evidence that you personally ran the task. Save your own local output when we work on the evidence stage.

## Task 2 — CSV ingestion

[ingest.py](ingest.py) loads the four-row synthetic teaching fixture in [readings.csv](readings.csv) using bound values and an UPSERT on (sensor_id, ts). These are test records, not measurements from physical sensors. Run it twice and compare the total row count and number of distinct sensor/time keys.

[task2_results.txt](task2_results.txt) is a placeholder for the output from those two local runs. [upsert_demo.py](upsert_demo.py) is a separate, optional status-table example; it is not evidence that the CSV ingestion task has been completed.

## Task 3 — Alarm and audit behaviour

[task3-triggers.sql](task3-triggers.sql) defines the vibration alarm and reading-value audit triggers. [test_triggers.py](test_triggers.py) exercises both paths. [trigger_cost.py](trigger_cost.py) compares repeated 10,000-row insert trials with and without the alarm trigger and writes local median timings to [task3-performance.txt](task3-performance.txt).

[task3_results.txt](task3_results.txt) is reserved for the actual output from test_triggers.py. The older output mixed a separate status-audit example with the reading trigger test; it has been cleared to avoid confusing the two.

## Task 4 — Read-only access

[task4-access.py](task4-access.py) creates an aggregated machine-health view and opens a read-only connection. It demonstrates file/connection-level restrictions, not database-user roles or fine-grained PostgreSQL-style privileges. The interpretation is in [task4-access-notes.txt](task4-access-notes.txt).

## Supplementary status-audit exercise

The status-table exercise is separate from the main reading alarm/audit schema:

1. Run [setup_status_audit.py](setup_status_audit.py).
2. Run [multi_update_test.py](multi_update_test.py) to update several status rows and check that each actual status change creates an audit record.
3. Run [trigger_demo.py](trigger_demo.py) to inspect installed trigger definitions without creating another schema.

This supplementary fixture is not required to interpret the main reading triggers.

## Learning notes and reflection

[integrity-notes.md](integrity-notes.md) explains the constraints and their limits. [Reflection 4](../Reflections/ref04.md) should describe only tests actually run, results actually observed and discussions that really happened.

## Course source

The sensor schema, UPSERT pattern, alarm trigger and audit trigger follow the [official HSBI Databases Module 4 instructions](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/04-integrity-constraints-and-triggers.md). The Python helpers and supplementary checks are this portfolio's implementations.
