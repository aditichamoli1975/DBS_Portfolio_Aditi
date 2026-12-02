# Module 6a — Analytical Engine and Parquet

This module expands the Module 5 reporting relation into a larger history, exports it to Parquet, compares analytical queries in SQLite and DuckDB, and measures where DuckDB is not the appropriate engine.

## Learning goals

- Build a reproducible history dataset from the Module 5 reporting table.
- Convert the same logical data into Parquet and verify row count and aggregate value.
- Compare equivalent dashboard and monthly queries using interleaved runs and medians.
- Read DuckDB EXPLAIN ANALYZE alongside SQLite EXPLAIN QUERY PLAN.
- Measure the cost of frequent single-row writes and point lookups.
- Evaluate Parquet compression and a repeatable refresh process.

## Run order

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

The Module 5 report table is the source for the history expansion. The generated SQLite database, CSV export and Parquet files are local artefacts and should not be committed.

## Evidence files

| File | Purpose |
|---|---|
| [prepare.py](../prepare.py) | Course example that creates the ten-period SQLite history and source CSV. |
| [to_parquet.py](../to_parquet.py) | Course example that expands the CSV into Parquet. |
| [race.py](../race.py) | Compares equivalent analytical queries and verifies their results. |
| [plan.py](../plan.py) | Prints DuckDB and SQLite plans for the dashboard aggregation. |
| [boundary.py](../boundary.py) | Repeated single-row insert and point-lookup comparison. |
| [single_write.py](../single_write.py) | Additional row-by-row versus batched insert experiment. |
| [compress.py](../compress.py) | Creates and verifies a Zstandard-compressed Parquet copy. |
| [refresh.py](../refresh.py) | Rebuilds the Parquet copy and optionally checks row count and aggregate sum. |
| [duckdb-notes.md](../duckdb-notes.md) | Local measurements, plans and interpretation. |
| [memo.md](../memo.md) | Workload recommendation and refresh conditions. |

## Results status

No benchmark timing, compression ratio or refresh output is claimed here until it has been generated on the local machine. Use [duckdb-notes.md](../duckdb-notes.md) to record the actual Python, SQLite and DuckDB versions, timings, plans and verification results.

The row-count and aggregate-sum checks are useful consistency tests, but they are not cryptographic checksums and do not establish freshness.

## Course source

The build, Parquet conversion, race, plan and boundary exercises are based on the [official HSBI Databases Module 6a instructions](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/06a-duckdb-analytical-engine.md). The two data preparation scripts are retained as course examples and labelled at source.
