# Module 6 — Analytical Engine & Polyglot Persistence (Modules 6a and 6b)

This folder preserves the existing Module 6 evidence. The official course divides this block into **Module 6a — The Analytical Engine (DuckDB)** and **Module 6b — Polyglot Persistence & the Decision**. The 6a scripts remain in this folder; the separate 6b evidence is in the repository-level `Module06b/` folder. See the [Module06a evidence index](../Module06a/README.md) and [Module06b README](../Module06b/README.md).

The goal is to compare SQLite, DuckDB, Parquet, JSON and key-value storage using measurements and practical evidence.

## Rebuild and run Module 6a

The Module 6a history database depends on the denormalized report table created in Module 5. From the repository root, run the following in order:

~~~powershell
uv run python Module05/setup.py
uv run python Module05/normalize.py
uv run python Module05/validate.py
uv run python Module06/prepare.py
uv run python Module06/to_parquet.py
uv run python Module06/race.py
uv run python Module06/plan.py
uv run python Module06/boundary.py
uv run python Module06/compress.py
uv run python Module06/refresh.py --check
uv run python Module06/refresh.py --check
~~~

The scripts create local database, CSV and Parquet outputs. The generated Module06/report_jobpart.csv file and database/Parquet files are excluded from Git. The refresh check should be run twice to demonstrate repeatability; retain the actual output from both runs.


## Learning Goals

### LG1 — JSON

Store semi-structured data (JSON) inside SQLite and query it with `json_extract`, `json_each`, and an expression index.

**Evidence:** [Task 1 evidence and status](#task-1--json-metadata-inside-sqlite)

### LG2 — Columnar

Use DuckDB for analytical queries directly over Parquet and CSV, and explain why a columnar engine wins.

**Evidence:** [Task 2 evidence and status](#task-2--duckdb-analytics-over-files)

### LG3 — Key-value

Implement and evaluate a key-value store for a simple access pattern.

**Evidence:** [Task 3 evidence and status](#task-3--a-key-value-store-for-the-dashboard)

### LG4 — ACID-CAP

Explain ACID vs. BASE and the CAP theorem in terms of the systems actually tested.

**Evidence:** [Task 4 evidence and status](#task-4--name-the-paradigm)

### LG5 — Choose

Choose an engine for a workload and defend the choice with a measurement.

**Evidence:** [Task A, Task 2, and Task 3 evidence](#task-a--study-the-card-sort)

---

## Task A — Study: the card sort

**Evidence:** [Task A files and status](#evidence-files-and-status)

- [Engine notes](engine-notes.md): workload-by-workload choices grounded in Module06a measurements and Module06b evidence.

## Task 1 — JSON metadata inside SQLite

**Evidence:** [Task 1 files and status](#evidence-files-and-status)

- [SQL setup and queries](task1-json.sql)
- [Captured query-plan output](task1-json-output.txt)
- [Runnable JSON benchmark](../Module06b/json_bench.py) and [output](../Module06b/json_bench-output.txt)

## Task 2 — DuckDB analytics over files

**Evidence:** [Task 2 files and status](#evidence-files-and-status)

- [DuckDB analytics script](analytics.py)
- [SQLite equivalent](analytics_local.py)
- [Single-row write boundary benchmark](single_write.py)
- [Measured comparison and query-plan notes](duckdb-notes.md)

## Task 3 — A key-value store for the dashboard

**Evidence:** [Task 3 files and status](#evidence-files-and-status)

- [Key-value vs. SQLite benchmark](../Module06b/kv_compare.py)
- [Benchmark output](../Module06b/kv-compare-output.txt) (captured in a separate Python environment; rerun locally)
- [Detected shelve backend](../Module06b/shelve-backend.txt)
- [Lab notes](../Module06b/lab.md) and [decision record](../Module06b/decision-record.md)

## Task 4 — Name the paradigm

**Evidence:** [Task 4 files and status](#evidence-files-and-status)

- ACID / BASE / CAP explanation and observations in [lab.md](../Module06b/lab.md).

## Task 5 — Decision

Choose the appropriate storage engine for each workload and justify the decision with measured evidence.

**Evidence:** [Decision evidence and status](#evidence-files-and-status)

## Task 6 — Full-text search (Stretcher)

Optional extension: full-text search with ranking, prefix, phrase, and column search.

## Task 7 — Case studies (Stretcher)

Optional extension: compare real-world persistence choices and explain their trade-offs.

---

## Module 06a — The Analytical Engine

Completed work includes:

- SQLite history database and Parquet conversion.
- SQLite vs. DuckDB analytical query benchmarks.
- `EXPLAIN ANALYZE` investigation.
- Insert and lookup boundary benchmark.
- Snappy vs. Zstd compression comparison.
- Decision memo and refresh pipeline.
- A saved record of two `refresh.py --check` runs; rerun both locally before submission.

See [DuckDB notes](duckdb-notes.md) for the measurements and results, and the [Module06a README](Module06a/README.md) for the overview.

## Evidence files and status

The links below open evidence files that are currently present in this repository.

### Module 06a — available evidence

- [DuckDB benchmark notes](duckdb-notes.md)
- [Decision memo](memo.md)
- [Benchmark planning script](plan.py)
- [Data preparation script](prepare.py)
- [SQLite vs. DuckDB benchmark script](race.py)
- [Insert and lookup boundary benchmark](boundary.py)
- [Compression benchmark](compress.py)
- [Refresh and validation script](refresh.py)
- [Parquet conversion script](to_parquet.py)

### Module 06b — evidence files added

- [Module06b overview](../Module06b/README.md)
- [Lab evidence template](../Module06b/lab.md) — add your own server/concurrency observations and pod discussion.
- [Decision record](../Module06b/decision-record.md) — complete the TODO rows with your course evidence.
- [JSON benchmark](../Module06b/json_bench.py) and [captured output](../Module06b/json_bench-output.txt).
- [Key-value benchmark](../Module06b/kv_compare.py), [captured timing output](../Module06b/kv-compare-output.txt), and [shelve backend note](../Module06b/shelve-backend.txt).

The JSON and key-value benchmark output files are clearly labeled as captured in a separate Python environment. Rerun the scripts locally and replace those results with your own before submitting.

## Still open

- [ ] Complete Module06b tasks and add their evidence files.
- [ ] Finish the decision record with the Module06b results.
- [ ] Discuss Reflection 06 with the pod.
- [ ] Add `Reflections/ref06a.md` after the pod reflection.

## Reflection

- Reflection 06 (to do, with the pod)
