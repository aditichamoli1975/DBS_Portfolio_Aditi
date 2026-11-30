# Reflection 6b — Polyglot Persistence and the Engine Decision

## Take-away

Polyglot persistence is not about collecting as many database products as possible. It is about matching a data model and engine to a specific access pattern, then being able to explain the cost of that choice. A relational table, a JSON column and a key-value store each make different operations convenient.

## What went well

The portfolio includes a SQLite JSON experiment, an expression index and a key-value comparison. The recorded JSON plan shows the indexed json_extract expression using the index, while a different expression using the ->> shorthand scans the table. This is a useful reminder that expression indexes depend on the expression used in the query.

## What was difficult

The benchmark output for the key-value comparison is explicitly marked as captured in a separate environment. It is useful as a reproducibility example, but it is not my local performance evidence. The PostgreSQL concurrency activity also requires access to the authorized course server; a prepared runner is not proof that the server exercise has been completed.

## Exploration and open questions

The current decision record recommends SQLite for operational writes and local point lookups, and DuckDB with Parquet for large analytical reports. That division is supported by the Module 6a results, but the JSON/key-value choice and the server/concurrency row still need my own local or class-session evidence.

## Interaction with peers and instructors

[Record the real discussion with the neighbouring pod and the question or challenge they raised. If the discussion did not happen, state that honestly.]

## How I verified AI suggestions

[Record the actual AI recommendation you checked and the experiment or course source used to verify it. If you did not use AI, state that.]

## Help and extra work

[Record genuine help received or given.]

## Evidence and next step

See [Module 6b](../Module06b/README.md), [lab notes](../Module06b/lab.md) and the [decision record](../Module06b/decision-record.md). Rerun the JSON and key-value scripts locally, complete the authorized PostgreSQL activity if available, and replace reference timings with actual results before finalising the engine decision.
