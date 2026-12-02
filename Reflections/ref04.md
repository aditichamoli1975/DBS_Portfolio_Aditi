# Reflection 4 — Integrity, Constraints and Edge Triggers

> **Personal draft for Aditi to review.** The explanations refer to the Module 4 implementation. The actual two-run ingestion result, trigger test and benchmark must be confirmed from a local run before I describe them as completed work.

## What I take from this module

Data integrity is strongest when the database itself enforces the rules. Application-side validation is useful, but data can also arrive through a CSV import, maintenance script or another application. NOT NULL, UNIQUE, CHECK, PRIMARY KEY, FOREIGN KEY and STRICT typing help make invalid states harder to store.

Foreign-key enforcement in SQLite deserves special attention because it must be enabled for each connection. A schema declaration alone does not prove that a particular connection is enforcing the relationship.

## What the ingestion and triggers illustrate

UPSERT can make a repeated import idempotent when the table has a suitable unique key, such as a sensor identifier and timestamp. The important test is not simply that the script runs twice; it is that the second run does not create duplicate logical readings.

A trigger can create an alarm when a reading crosses a threshold or preserve old and new values in an audit table. That convenience has a cost: trigger work happens as part of the write path. I should measure the overhead with repeated runs and explain the test conditions before drawing a conclusion.

## What I still need to demonstrate

I need to rebuild the edge database, run ingestion twice and compare row counts, then run the alarm and audit assertions. I should also verify the read-only connection and repeat the trigger-cost benchmark locally. Saved output from another run is not a substitute for this evidence.

## Personal evidence to add

- Row count after the first and second ingestion runs: [paste]
- Actual alarm and audit rows: [paste]
- Trigger benchmark runs, median and environment: [paste]
- Foreign-key test with enforcement off/on: [paste]
- Actual AI use, peer feedback or help exchanged: [record only if it happened]

## Next step

Follow the ordered commands in [Module 4](../Module04/README.md) and retain the output from my own run.

## What I can improve next

I can make the integrity evidence stronger by pairing each important constraint with both a valid case and an invalid case, and by showing the actual database response. I should verify foreign-key enforcement on the exact connection used by the test. For ingestion, I can distinguish idempotency from unchanged data by checking the logical key count and whether updated values are expected. For triggers, I can report correctness separately from performance and use comparable repeated measurements.

*Suggested critical-review prompt:* [Module 4 prompt in the AI prompt bank](../docs/AI_PROMPT_BANK.md#module-4--integrity-ingestion-and-trigger-review).
