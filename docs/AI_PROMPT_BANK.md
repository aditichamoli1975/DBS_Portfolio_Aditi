# AI Prompt Bank — Critical Review for Modules 1–6b

These are **suggested prompts**, not a record of prompts already used. Use them only when you actually run an AI-assisted review. Keep the prompt, the response, any changes you make, and the independent test results together in the relevant module worksheet. Never treat an AI answer as evidence that code or SQL is correct.

A useful workflow is: provide the relevant schema and task; ask for assumptions and risks; request a review rather than an unquestioned solution; then test every important claim against the database, source code, query plan, or course requirements.

## Module 1 — Local-first and query correctness

> I am reviewing a SQLite exercise that stores timestamped sensor readings. Given the table definition and the rolling-average SQL below, identify the intended output grain, explain the window frame row by row, and flag possible errors involving timestamp ordering, duplicate timestamps, NULL values, and the first few rows in each partition. Do not silently rewrite the query. First list your assumptions, then propose a small set of SQL checks and a hand-calculable test dataset that would distinguish a correct result from a plausible but incorrect one. Finally, explain what EXPLAIN QUERY PLAN can and cannot tell me about correctness and performance.

**Verify independently:** run the query; inspect a small hand-checkable subset; test duplicate timestamps and boundary rows; inspect the plan; record the actual output.

## Module 2 — Legacy schema and data-contract review

> Act as a database design reviewer. Using the schema, sample rows, and defect queries I provide, reconstruct the likely entities, candidate keys, relationship cardinalities, and functional dependencies. Separate facts supported by the data from assumptions that need confirmation. Identify orphan references, duplicate natural keys, invalid domains, and attributes that encode multiple values. For each issue, explain the downstream reporting or operational risk and propose the smallest suitable repair using relational constraints or a junction table. Then review the proposed Pydantic validation and SQLAlchemy/DDL constraints: identify rules enforced only in the application, rules enforced only in the database, and mismatches between the two. Do not claim a rule is enforced unless the supplied DDL or a test demonstrates it.

**Verify independently:** compare the inferred model with the actual rows; run invalid inserts directly against the database; run application validation tests; check that each expected rejection occurs.

## Module 3 — SQL review, query plans and injection

> Review this dashboard query as a senior SQL engineer. Before suggesting changes, state what one output row represents and trace the join cardinalities. Check whether any one-to-many join can multiply revenue or customer counts, whether the date interval has correct inclusive/exclusive boundaries, and how NULLs and duplicate records affect the result. Then inspect the supplied EXPLAIN QUERY PLAN and explain each scan, indexed search, temporary B-tree and join lookup in context. Evaluate the benchmark design: identify confounding factors, cumulative index effects, warm-up/cache issues and whether the result sets are compared for equivalence. Finally, review the input-handling code for SQL injection; distinguish values that should be bound parameters from identifiers that require an allow-list. Return a test plan, not just rewritten SQL.

**Verify independently:** compare result grain and totals; test date boundaries and unusual values; rerun each benchmark configuration; test the injection payload and safe parameterized path.

## Module 4 — Integrity, ingestion and trigger review

> Review this SQLite schema and ingestion/trigger implementation against the stated data rules. Build a matrix with each invariant, the database mechanism intended to enforce it, a valid test, an invalid test, and the expected outcome. Pay special attention to SQLite connection-level foreign-key enforcement, NULL behaviour in CHECK constraints, UPSERT conflict keys, and whether a second ingestion run is genuinely idempotent. For each trigger, trace the INSERT and UPDATE paths and identify recursion, duplicate audit, missing audit, or unintended side-effect risks. Separate correctness tests from performance measurements and propose a fair repeated benchmark for trigger overhead. Do not infer success from the existence of a test file.

**Verify independently:** execute valid and invalid writes; query PRAGMA foreign_keys on the test connection; ingest twice; inspect alarm/audit rows; repeat timings with comparable inputs.

## Module 5 — Normalization and benchmark method

> Evaluate this relation and its proposed normalized and denormalized designs. Derive candidate keys and functional dependencies from the supplied requirements, identify update/insert/delete anomalies, and explain which decomposition addresses each one. Check whether the normalized and denormalized benchmark queries are semantically equivalent, including grouping, filters, NULL handling and row counts. Critique the benchmark method for warm-up, repeated runs, median/spread, write-cost comparability, storage measurement and environment disclosure. Then write a conditional recommendation for the stated read/write workload, explicitly including refresh cost, staleness and consistency risk. If the evidence is insufficient, say what additional measurement is needed instead of choosing a winner.

**Verify independently:** validate keys and dependencies; compare query outputs exactly; repeat measurements from equivalent database states; inspect storage; test refresh and consistency behaviour.

## Module 6a — DuckDB, Parquet and fair comparison

> Review this SQLite-versus-DuckDB analytical experiment. Check that both engines query equivalent data with equivalent filters and result semantics. Identify possible effects from CSV/Parquet conversion, compression, caching, run order, parallelism and different data types. Propose an interleaved benchmark protocol and specify which individual timings, median and spread should be reported. Explain the supplied DuckDB EXPLAIN ANALYZE output by identifying the operator that dominates work and why. Assess the row-count/checksum validation and refresh process, including how a stale or partially refreshed analytical copy would be detected. Finish with a workload-bounded recommendation that distinguishes analytical scans from transactional point writes.

**Verify independently:** compare row counts and checksums; inspect the actual plan; run interleaved repetitions; record file sizes and codec; execute refresh validation twice.

## Module 6b — Polyglot persistence and engine selection

> Act as an architecture reviewer for this workload description. For each access pattern, compare relational tables, SQLite JSON with expression indexes, a key-value store, and a client/server relational database only where relevant. Evaluate consistency, transactions, query flexibility, indexing, concurrency, durability, backup, operations and failure recovery. For the JSON experiment, explain why an expression index may be used for one expression but not a logically similar expression, using the supplied query plans. For the key-value benchmark, identify what the selected library's actual backend means for persistence and portability. Separate local SQLite writer-lock results from any observations of a remote PostgreSQL server. Produce a decision table that ties every recommendation to a measured observation or labels it as an assumption; do not fabricate measurements or classroom observations.

**Verify independently:** save both JSON plans; inspect the key-value backend and persistence; repeat local benchmarks; record server observations only from an authorized course environment; document limitations.

## How to record an AI-assisted review

For each real interaction, record:

1. Date and assistant/model.
2. Exact prompt used (including the schema/query/code supplied, omitting secrets).
3. The useful suggestion and any uncertainty or mistake identified.
4. What I accepted, rejected or changed, and why.
5. The independent test or measurement performed.
6. The actual result and what I learned.

If no AI assistant was used for a task, state that plainly. A suggested prompt in this file is not proof of AI use, and an AI-generated explanation is not proof that the underlying SQL or code passed a test.
