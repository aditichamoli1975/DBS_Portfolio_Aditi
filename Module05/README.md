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
uv run python Module05/run_lab.py
~~~

The runner executes the individual scripts in the required order. If a step fails, run that script separately to inspect and fix the error.

The scripts create a local normalize.db file and temporary CSV exports for the DuckDB comparison. Generated database files are excluded from Git. The DuckDB benchmark exports SQLite tables to CSV before reading them, so it does not depend on DuckDB's downloadable SQLite extension.

## Evidence files

| Artefact | Purpose |
|---|---|
| [run_lab.py](run_lab.py) | Runs the complete Module 5 pipeline in order |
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

## Design interpretation

The maintenance workload is used here to compare operational storage with a read-optimised reporting shape. The normalized tables are the source of truth because machine, part and job facts should not need to be repeated in every report row. The denormalized table is a derived representation for a specific dashboard access pattern, so its refresh and consistency costs are part of the design—not implementation details to ignore.

My decision rule is to compare equivalent query results first, then compare repeated read timings, write cost and storage. The existing output files provide a starting point for understanding the scripts, but timings can vary by machine and environment. I will only present measurements from a fresh local run as my own performance evidence.


## Reproducibility and comparison checklist

A fair normalized-versus-reporting comparison needs more than two elapsed-time numbers:

1. Rebuild both representations from the same source fixture.
2. Run integrity checks and confirm that the two query forms return the same grouped values and row count.
3. Keep filter predicates, output columns and parameter values equivalent.
4. Separate warm-up from measured runs; report the number of repetitions and median, and retain the individual timings.
5. Record database file size after closing connections and completing writes/checkpoints.
6. Treat a single-run write measurement as an observation, not a stable estimate. Repeat it with the same initial database state.
7. Explain the maintenance cost of the denormalized representation: how it is refreshed and how stale or inconsistent report rows are prevented.

A denormalized table is a workload-specific read model, not automatically a replacement for normalized source tables. If the reporting query is faster but the refresh process is fragile or the data freshness requirement is strict, that operational cost belongs in the recommendation.
