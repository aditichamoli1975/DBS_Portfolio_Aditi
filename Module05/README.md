# Module 5 — Normalization and Read-Optimised Reporting

This module uses a generated maintenance dataset to examine functional dependencies, normalization, update anomalies and the cost of a denormalized reporting projection.

## Model and pipeline

The fixture contains 20,000 jobs with ten part rows per job. Machine, job and part facts recur across the flat relation. The exercise separates those facts into Machine, Part, Job and JobPart, then builds a reporting table for a date-filtered dashboard query.

Run the pipeline from the repository root:

```powershell
uv run python Module05/run_lab.py
```

The runner rebuilds the generated database and executes normalization, validation, the SQLite benchmark, write-cost, storage, update-count and DuckDB comparison steps. Generated databases and temporary exports are local artefacts; they should not be committed.

## Files and their roles

| File | Role |
|---|---|
| [setup.py](setup.py) | Creates the deterministic flat source fixture. |
| [task2-normalize.sql](task2-normalize.sql) and [normalize.py](normalize.py) | Decompose the flat relation into four normalized relations. |
| [task3-report.sql](task3-report.sql) | Creates a derived report table with an index for the date filter. |
| [validate.py](validate.py) | Checks row counts, selected dependencies and foreign keys. |
| [benchmark.py](benchmark.py) | Compares equivalent normalized and report queries using repeated samples and medians. |
| [write_cost.py](write_cost.py) | Compares committed writes for the three representations. |
| [storage.py](storage.py) | Reports database allocation and, if supported, per-object page usage. |
| [update_count.py](update_count.py) | Counts how many rows carry one machine's site value in each design. |
| [duckdb_benchmark.py](duckdb_benchmark.py) | Compares the same analytical query in DuckDB after a temporary CSV transfer. |
| [normalization-notes.md](normalization-notes.md) | Explains dependencies, anomalies and the decomposition. |
| [recommendation-memo.md](recommendation-memo.md) | Records the workload decision and its evidence requirements. |

## How to interpret the experiment

The normalized tables are the authoritative model. The report table is a read model whose repeated attributes create a refresh obligation. The comparison is useful only if both query versions return the same grouped values and use the same filter.

The checked-in SQLite performance, write-cost and DuckDB result files are placeholders until fresh local runs have been recorded. Do not cite old timings as if they were measured on this computer. The scripts will write result files when run.

Record the Python, SQLite and DuckDB versions, trial count, query order and any unavailable features such as SQLite's dbstat virtual table. A benchmark result without its environment and limitations is not enough to justify a storage decision.

## Personal learning evidence

Use [Reflection 5](../Reflections/ref05.md) to record what you actually tested, what surprised you, any pod discussion that took place, and how the evidence changed your design choice. Do not fill in discussion or measurement details from an example.

## Course source

The exercise's workload and decomposition requirements are from the [official HSBI Databases Module 5 instructions](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/05-normalization-vs-denormalization.md). The SQL decomposition is labelled at source; the Python fixture generator and supporting checks are maintained as this portfolio's implementation.
