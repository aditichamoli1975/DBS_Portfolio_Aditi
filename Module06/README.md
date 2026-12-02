# Module 6 — Analytical Engines and Polyglot Persistence

The course divides this block into two connected parts:

- **Module 6a:** analytical workloads, DuckDB and Parquet.
- **Module 6b:** flexible data, key-value access, concurrency and workload-based storage decisions.

The scripts in this folder support Module 6a. The separate [Module06b folder](../Module06b/README.md) contains the JSON, key-value and decision evidence.

## Module 6a run order

From the repository root:

    uv run python Module05/setup.py
    uv run python Module05/normalize.py
    uv run python Module05/validate.py
    uv run python Module05/benchmark.py
    uv run python Module06/prepare.py
    uv run python Module06/to_parquet.py
    uv run python Module06/race.py
    uv run python Module06/plan.py
    uv run python Module06/boundary.py
    uv run python Module06/single_write.py
    uv run python Module06/compress.py
    uv run python Module06/refresh.py --check

Run the refresh check a second time and retain both outputs in [duckdb-notes.md](duckdb-notes.md). The scripts generate local databases, CSV and Parquet files; these are not portfolio source files.

## Module 6a evidence

- [Module 6a overview](Module06a/README.md)
- [Benchmark notes and local result template](duckdb-notes.md)
- [Decision memo](memo.md)
- [Engine selection notes](engine-notes.md)
- [History preparation](prepare.py) and [Parquet conversion](to_parquet.py)
- [Analytical comparison](race.py), [plan inspection](plan.py), and [OLTP boundary](boundary.py)
- [Batched insert comparison](single_write.py), [compression check](compress.py), and [refresh script](refresh.py)

The history preparation and Parquet conversion scripts reproduce course examples. The timing and decision records must be completed from local runs.

## Supplementary JSON example

[task1-json.sql](task1-json.sql) is a small three-row JSON warm-up. It is not the 1,000-row benchmark and not the main Module 6b task. The main JSON exercise is [Module06b/json_bench.py](../Module06b/json_bench.py).

## Module 6b evidence

See the [Module 6b overview](../Module06b/README.md), [lab notes](../Module06b/lab.md), [decision record](../Module06b/decision-record.md) and [project ticket](../Module06b/project-ticket.md). Those pages distinguish course examples from local measurements and personal class evidence.

## Evidence status

Generated measurements from another environment have been removed from the notes. Replace the placeholders with local results and actual pod observations before treating either module as complete.

## Course sources

- [Official Module 6a instructions](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/06a-duckdb-analytical-engine.md)
- [Official Module 6b instructions](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/06b-polyglot-persistence.md)
