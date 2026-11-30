# Reflection 4 — Integrity, Constraints and Edge Triggers

## Take-away

The database should reject invalid data at the point where it is stored. Application validation is useful, but it cannot be the only protection because data can enter through scripts, imports or another application. Constraints and triggers make the rules part of the database itself.

## What went well

The saved constraint tests show CHECK, NOT NULL, PRIMARY KEY and STRICT typing rejecting invalid values. The UPSERT exercise was run twice and the final row count remained one, which demonstrates idempotent ingestion for the tested key. The trigger experiment also makes the cost of automatic work visible: the recorded insertion time increased from 0.006617 seconds without the trigger to 0.020664 seconds with it for the 10,000-row test.

## What was difficult

The main trade-off is that triggers keep derived actions close to the data, but every qualifying write pays for that extra work. The benchmark suggests a substantial overhead in this test, so I should not add triggers without considering the write rate and the value of the rule they enforce.

## Exploration and open questions

The generated column and audit trigger show two different kinds of database-side automation. A generated value is derived from the row itself; an audit trigger records an event caused by a change. I also need to keep SQLite's foreign-key setting in mind because enforcement must be enabled on each connection.

## Interaction with peers and instructors

[Describe the actual pod discussion, peer review or instructor feedback. Do not infer this from the files.]

## How I verified AI suggestions

[Record any real AI-generated DDL or trigger suggestion and how you tested it with valid and invalid inserts. If you did not use AI, say so.]

## Help and extra work

[Record real help received or given.]

## Evidence and next step

See [Module 4](../Module04/README.md). Before submission, rerun the constraint and trigger tests, confirm the two-run ingestion result and save the local output with the SQLite/Python versions.
