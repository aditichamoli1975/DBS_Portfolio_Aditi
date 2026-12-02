# Module 4 — Integrity Study Notes

## What the database can enforce

A successful INSERT only means that SQLite accepted the statement under the active schema and connection settings. It does not prove that the value is meaningful for the business domain.

- NOT NULL prevents a required attribute from being absent.
- PRIMARY KEY and UNIQUE constraints prevent duplicate identifiers.
- CHECK constraints enforce predicates that can be expressed over the row.
- FOREIGN KEY constraints ensure referenced records exist when enforcement is enabled.
- STRICT tables restrict storage classes and reject values that cannot be losslessly converted to the declared type.
- A generated column derives a value from stored attributes rather than relying on every application to calculate it consistently.

A CHECK condition that evaluates to NULL is not the same as a false condition. If NULL must be forbidden, pair the CHECK with NOT NULL.

## Connection-level foreign-key enforcement

SQLite foreign-key enforcement is enabled per connection. It must be activated on every connection that writes or checks the database. Turning it on does not retroactively repair invalid rows that were inserted while enforcement was disabled; those rows need to be found and corrected explicitly.

## UPSERT and replay safety

The ingestion key is the pair (sensor_id, ts). A unique index makes that pair enforceable. The UPSERT updates the existing reading when the same key is replayed, avoiding a second logical record for the same sensor and timestamp.

Idempotency should be tested by running the same CSV twice and checking the number of distinct keys after each run. A second run may update values if the source has changed; idempotency is about avoiding duplicate logical records.

## Trigger responsibilities

The alarm trigger creates a derived event when a vibration reading crosses the threshold. The audit trigger records the old and new reading values on update. These actions happen inside the database write operation, so they cannot be bypassed merely by using a different Python loader.

The trigger benchmark should measure the same input with and without the trigger, repeat the experiment, and report a median. Timing from one environment should not be treated as a general performance guarantee.

## Pod discussion and personal observations

- Constraint behaviour that surprised me during a local test: **Add after running the tests**
- Most difficult rule to explain and why: **Add in my own words**
- Question or alternative raised in the pod: **Not recorded yet**
- What changed in my understanding: **Add only after the discussion**

## Course source

The schema and the ingestion/trigger tasks follow the [official HSBI Databases Module 4 instructions](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/04-integrity-constraints-and-triggers.md). Personal observations and pod discussion remain to be completed from actual work.
