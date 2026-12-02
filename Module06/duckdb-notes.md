# Module 6a — DuckDB and Parquet Evidence Log

This page records the results from the local run. The old timing tables and refresh outputs have been removed because they were not verified on this machine.

## Task 1 — Build the history

The source is Module05/normalize.db and its report_jobpart table. The preparation script creates ten date-shifted copies, so the expected history size is ten times the source row count.

- Source report rows: **Record after running**
- History rows: **Record after running**
- SQLite aggregate SUM(part_price): **Record after running**
- Python and SQLite versions: **Record after running**

Run from the repository root:

    uv run python Module06/prepare.py

## Task 2 — Convert to Parquet

- Parquet row count: **Record after running**
- Parquet aggregate SUM(part_price): **Record after running**
- SQLite/Parquet row and sum comparison: **Record PASS/FAIL**
- SQLite database size: **Record after running**
- Parquet file size: **Record after running**

Run:

    uv run python Module06/to_parquet.py

The row count and aggregate sum are useful checks that both engines are processing the same logical dataset. They are not a cryptographic proof that every row is identical.

## Task 3 — Compare analytical queries

The benchmark warms both engines, alternates their execution order, verifies result equivalence and reports the median and range.

| Query | SQLite median | DuckDB median | Speed-up |
|---|---:|---:|---:|
| Dashboard aggregation | **Add local result** | **Add local result** | **Calculate from local medians** |
| Monthly aggregation | **Add local result** | **Add local result** | **Calculate from local medians** |

Run:

    uv run python Module06/race.py

Record the number of runs, environment, and whether both result sets matched. Do not copy timing values from another computer.

## Task 4 — Read the plans

Run:

    uv run python Module06/plan.py

- DuckDB operator that processes the Parquet scan: **Describe the local EXPLAIN ANALYZE output**
- Rows read by the scan: **Record**
- Operator responsible for grouping: **Record**
- SQLite access plan and temporary structures: **Record**
- What the plan explains about the timing difference: **Write after inspecting the output**

## Task 5 — Measure the OLTP boundary

Run:

    uv run python Module06/boundary.py
    uv run python Module06/single_write.py

Record the medians and ranges from your own run:

| Operation | SQLite | DuckDB |
|---|---:|---:|
| Single-row inserts | **Add** | **Add** |
| Point lookups | **Add** | **Add** |
| Batched inserts (executemany) | **Add** | **Add** |

The first script compares single-row writes and point lookups. The second isolates row-by-row versus batched insertion. Keep the two experiments distinct when interpreting the results.

## Compression extension

Run:

    uv run python Module06/compress.py

- Source Parquet size: **Add**
- Zstandard Parquet size: **Add**
- Percentage reduction: **Add**
- Row count and aggregate sum preserved: **Record PASS/FAIL**

## Task 6 — Decision and freshness

The provisional architecture is SQLite for operational writes and point lookups, with a Parquet copy queried by DuckDB for large analytical scans. This choice must be defended using the local results above and the actual freshness requirement.

The refresh script can rebuild the Parquet file from the SQLite history. Its --check option compares row count and rounded SUM(part_price); it cannot detect every possible row-level corruption and does not prove freshness.

## Refresh reproducibility

Run twice:

    uv run python Module06/refresh.py --check
    uv run python Module06/refresh.py --check

- First run output: **Paste actual output**
- Second run output: **Paste actual output**
- Did row count and aggregate sum match both times? **Record**
- Did file size or elapsed time vary? **Explain from the local runs**

## Pod discussion

- Objection or question actually raised: **Not recorded yet**
- Which result changed or confirmed the decision: **Add after the discussion**
- What I would change if freshness had to be under five minutes: **Add own reasoning**

## Course source

The build, Parquet, race, plan and boundary exercises follow the [official HSBI Databases Module 6a instructions](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/06a-duckdb-analytical-engine.md). The measured values above must come from a fresh local run.
