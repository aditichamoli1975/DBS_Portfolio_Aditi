# Module 4 — Data Integrity, Constraints and Edge Triggers

This module uses an industrial sensor database to demonstrate that data rules should be enforced where the data is stored. The exercises cover SQLite constraints, foreign keys, STRICT typing, generated columns, UPSERT, triggers, audit records and read-only access.

## Learning goals

1. Use NOT NULL, UNIQUE, CHECK, PRIMARY KEY, FOREIGN KEY and STRICT.
2. Derive values with a generated column.
3. Use triggers for alarms and audit history.
4. Make ingestion idempotent with UPSERT.
5. Explain read/write access in an embedded database and compare it with server-side permissions.

## Rebuild and run the edge database exercise

Run from the repository root in PowerShell:

~~~powershell
uv run python Module04/setup_db.py
uv run python Module04/ingest.py
uv run python Module04/ingest.py
uv run python Module04/apply_triggers.py
uv run python Module04/test_triggers.py
uv run python Module04/task4-access.py
uv run python Module04/setup_status_audit.py
uv run python Module04/multi_update_test.py
~~~

The setup script creates two sensors and the STRICT schema. The CSV loader uses bound parameters and UPSERT. Running it twice should not duplicate the four sensor readings because the unique sensor/timestamp index is enforced. The trigger test inserts a high-vibration row, checks the alarm record, updates that row and checks the audit record. The access script creates a health view and demonstrates a read-only connection.

## Task 1 — Constraint acceptance

- [task-a-acceptance.sql](task-a-acceptance.sql) and [task-a-followup.sql](task-a-followup.sql) contain positive and negative SQL examples.
- [task1_results.txt](task1_results.txt) records rejection of an out-of-range value, NULL, duplicate key and invalid STRICT type.
- [foreign_key_results.txt](foreign_key_results.txt) records the difference between foreign-key enforcement being off and on.

Run the SQL in the sqlite3 shell so the error messages and shell output are visible. SQLite foreign-key enforcement must be enabled on each connection.

## Task 2 — Idempotent ingestion

- [ingest.py](ingest.py) reads [readings.csv](readings.csv).
- The unique key is (sensor_id, ts).
- [task2_results.txt](task2_results.txt) records the two-run UPSERT test for the separate sensor-status example.

Keep the output from your local two-run test and verify the row count after each run.

## Task 3 — Alarm and audit triggers

- [task3-triggers.sql](task3-triggers.sql) creates the vibration alarm and reading audit triggers.
- [test_triggers.py](test_triggers.py) asserts that a high-vibration insert creates an alarm and that an update records old and new values.
- [trigger_cost.py](trigger_cost.py) compares a 10,000-row insert with and without the alarm trigger.
- [task3-performance.txt](task3-performance.txt) contains a recorded timing from an earlier run.

A trigger adds work to the write path. The saved benchmark records 0.006617 seconds without the trigger and 0.020664 seconds with it, approximately 212.28% overhead. Rerun locally before presenting these values as current.

## Task 4 — Access control

[task4-access.py](task4-access.py) creates a machine-health view, opens the database with mode=ro and confirms that a write attempt is rejected. This is a file/connection-level control; it is not equivalent to PostgreSQL GRANT/REVOKE user management.

## Additional examples

- [trigger_demo.py](trigger_demo.py) and [multi_update_test.py](multi_update_test.py) demonstrate per-row audit behavior for status updates. Run [setup_status_audit.py](setup_status_audit.py) first; it creates an isolated status/audit schema and trigger in the generated edge.db file.
- [upsert_demo.py](upsert_demo.py) demonstrates a status UPSERT.
- [integrity-notes.md](integrity-notes.md) records observations.

## Reflection

See [Reflection 4](../Reflections/ref04.md). Record the actual local output, SQLite version, trigger benchmark method, and any real peer discussion before submission.

## Why these integrity rules matter

This module takes the telemetry theme one step closer to a dependable ingestion pipeline. A reading should not become trusted just because an insert statement succeeded: the database must reject invalid ranges, missing references and duplicate sensor/time combinations. The examples deliberately separate three responsibilities: schema constraints protect stored facts, UPSERT makes repeated ingestion safe, and triggers record derived alarm/audit events.

My design question is: **what must remain true even if the Python loader is changed or bypassed?** Those rules belong in the database schema wherever SQLite can enforce them. The read-only demonstration is deliberately described as a file/connection boundary, not as a substitute for server database user permissions.


## Integrity verification checklist

Use this sequence when reviewing the exercise:

- Open a fresh connection and explicitly enable foreign keys with `PRAGMA foreign_keys = ON`; SQLite does not make that setting a permanent database-file property.
- Query `PRAGMA foreign_keys` on the same connection used for the test.
- Test one valid insert and at least one invalid insert for each important CHECK, NOT NULL, UNIQUE and FOREIGN KEY rule.
- Run the CSV ingestion twice and compare the key count before and after the second run. Idempotency means the second run does not create duplicate logical readings; it does not mean every column must remain unchanged if the incoming values were updated.
- Test trigger behaviour for both INSERT and UPDATE paths, and inspect the actual alarm/audit rows rather than relying only on printed messages.
- Keep trigger timing separate from correctness tests. Use repeated runs and identical input sizes when measuring overhead.

The read-only connection example demonstrates protection through the SQLite connection/file boundary. It should not be described as user-level role-based access control: SQLite does not provide the same database-user and GRANT model as a client/server DBMS.
