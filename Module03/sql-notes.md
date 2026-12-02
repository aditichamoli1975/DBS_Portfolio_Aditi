# Module 3 — Query and Security Notes

## Reading a query plan

SQLite's EXPLAIN QUERY PLAN output describes the access strategy chosen for a statement.

- SCAN means the engine walks through a table or index.
- SEARCH means it uses a lookup condition to visit a subset of rows.
- USING INDEX identifies an index selected for that access.
- USING COVERING INDEX means the index contains the values needed for that part of the query.
- USE TEMP B-TREE indicates a temporary structure for an operation such as grouping, sorting or DISTINCT.

A plan is evidence about the access path, not a direct measurement of elapsed time. The same plan can take different amounts of time on different machines, and a plan that uses an index is not automatically faster for every workload.

## The dashboard query

The Task 1 query joins customer, orders, order_line and product. The date range restricts orders to 2025; the grouping then produces one result per city. Counting distinct customer identifiers is important because a customer may have multiple orders and multiple order lines.

The query and deterministic fixture are part of the [official Module 3 materials](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/03-llm-assisted-sql-and-query-profiling.md). The portfolio result file is labelled as reference output until it is regenerated locally.

## Why indexes must be tested against a workload

An index has a storage and write-maintenance cost. A date index may help a selective single-day lookup but contribute little to an aggregate that still processes a large fraction of order lines. A foreign-key-like join column may change the plan without reducing elapsed time.

The benchmark therefore tests the dashboard with each candidate index separately. The single-day lookup is measured as a batch so that a very short query is not judged from one noisy timing. For each configuration, keep both the query plan and repeated timing samples.

## SQL injection

Building SQL by interpolating user text mixes data with SQL syntax. A value containing quotes or operators can alter the meaning of the statement. A bound parameter keeps the SQL structure fixed and sends the user value separately.

The vulnerable function in injection_demo.py is intentionally unsafe so the effect can be demonstrated. It must not be used in application code. The parameterized function is the safe pattern.

## Evidence still required

- [ ] Rebuild the fixture and confirm the Task 1 query result.
- [ ] Record local query plans and timings for each isolated index configuration.
- [ ] Record the before/after plan and amortized timing for the single-day lookup.
- [ ] Run the injection demonstration and save the actual output.
- [ ] Record the actual LLM prompt and the checks performed on its SQL, if the prompt was retained.

## Questions to revisit

- When does a table scan cost less than using an index?
- What changes when a function is applied to an indexed column?
- How do composite indexes differ from separate single-column indexes?
- Which correctness checks should be done before accepting an LLM-generated query?
