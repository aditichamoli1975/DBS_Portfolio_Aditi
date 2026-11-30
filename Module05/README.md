# Module 5 — Normalization vs. Denormalization

This module uses a synthetic maintenance workload to compare a flat relation, a normalized operational schema and a denormalized reporting table. The point is not to declare one design universally better; it is to identify the workload and measure the trade-offs.

## Learning goals

1. Derive functional dependencies and candidate keys.
2. Normalize a relation to 1NF, 2NF and 3NF and explain the anomalies removed.
3. Denormalize deliberately for a hot read path.
4. Measure read latency, write cost and storage.
5. Defend a design choice for the stated workload.

## Dataset and model

The setup script creates 200,000 job-part rows for 20,000 jobs, 50 machines and 40 distinct part identifiers. The source relation repeats machine and part attributes across job-part rows. The normalized model separates Machine, Part, Job and JobPart; the reporting table joins those facts for a read-heavy dashboard.

See [normalization-notes.md](normalization-notes.md) for functional dependencies and anomaly examples, and [recommendation-memo.md](recommendation-memo.md) for the recorded design recommendation.

## Rebuild and run

Run these commands from the repository root in order:

~~~powershell
uv run python Module05/setup.py
uv run python Module05/normalize.py
uv run python Module05/validate.py
uv run python Module05/benchmark.py
uv run python Module05/write_cost.py
uv run python Module05/storage.py
uv run python Module05/update_count.py
uv run python Module05/duckdb_benchmark.py
~~~

The scripts create a local normalize.db file and temporary CSV exports for the DuckDB comparison. Generated database files are excluded from Git. The DuckDB benchmark exports SQLite tables to CSV before reading them, so it does not depend on DuckDB's downloadable SQLite extension.

## Evidence files

| Artefact | Purpose |
|---|---|
| [setup.py](setup.py) | Builds the deterministic 200,000-row flat relation |
| [normalize.py](normalize.py) and [task2-normalize.sql](task2-normalize.sql) | Creates the normalized schema |
| [validate.py](validate.py) | Rebuilds the normalized/report tables and checks row counts and foreign keys |
| [benchmark.py](benchmark.py) | Compares equivalent normalized and denormalized SQLite queries using seven runs and medians |
| [task3-performance.txt](task3-performance.txt) | Previously recorded SQLite timings and plans; rerun before submission |
| [write_cost.py](write_cost.py) and [task3-write-cost.txt](task3-write-cost.txt) | Insert-cost comparison; the saved values are single-run measurements |
| [storage.py](storage.py) | Database size and optional per-table dbstat measurement |
| [update_count.py](update_count.py) | Compares the number of rows touched by a machine-site update |
| [duckdb_benchmark.py](duckdb_benchmark.py) | Exports normalized tables to CSV and compares equivalent DuckDB queries |
| [task5-duckdb-results.txt](task5-duckdb-results.txt) | Earlier DuckDB result file; regenerate locally |
| [recommendation-memo.md](recommendation-memo.md) | Workload-based design recommendation |

## How to interpret the results

The current saved SQLite output records 200,000 report rows, a normalized query average of 121.876 ms and a denormalized query average of 88.979 ms. The revised benchmark now reports medians and checks that both query designs return the same grouped result. Rerun it before using any timing value in the final report.

The saved write-cost output is a single run, so treat it as indicative rather than conclusive. The storage script reports total database size and attempts table-level measurement with dbstat; if dbstat is unavailable, state that limitation rather than inventing per-table sizes.

Normalization reduces repeated facts and the number of rows touched when a machine attribute changes. A denormalized report can reduce join work for a read-heavy dashboard, but it introduces refresh and consistency responsibilities. Keep normalized tables as the source of truth unless measurements and the update pattern justify another choice.

## Reflection

See [Reflection 5](../Reflections/ref05.md). Update the reflection and recommendation with the results from your own local run.
