# Reflection 6a — DuckDB as an Analytical Engine

## Take-away

DuckDB and SQLite solve different workload problems. SQLite is a strong fit for local transactional records and small point lookups. DuckDB is designed for scanning and aggregating larger columnar datasets, especially when those datasets are stored as Parquet files.

## What went well

The saved Module 6a notes compare the same analytical work over two million rows. In the recorded run, the dashboard query took 2,746.5 ms in SQLite and 26.2 ms in DuckDB; the monthly query took 3,740.8 ms and 56.2 ms respectively. The notes also compare single-row inserts and point lookups, where SQLite was substantially faster than the DuckDB executemany path.

## What was difficult

The important challenge is to avoid treating a single benchmark as a universal ranking of database engines. The result depends on the query, data format, cache state, hardware and measurement method. The course asks for interleaved runs and a median, so I need to confirm that the saved numbers were produced using that method before presenting them as final evidence.

## Exploration and open questions

The refresh check compares the SQLite and Parquet row counts and checksums. That is important because a fast analytical copy is only useful if it is refreshed and its contents can be checked. Compression also changes the storage cost: the notes record a smaller Zstd file than the Snappy file, but the choice should consider read/write cost as well as size.

## Interaction with peers and instructors

[Add what actually happened in the 6a studio and any feedback you received or gave.]

## How I verified AI suggestions

[Record any actual AI-generated SQL or performance explanation and how you checked it against EXPLAIN ANALYZE, row counts, checksums and timings. If no AI was used, state that.]

## Help and extra work

[Record genuine help or additional work.]

## Evidence and next step

See [Module 6a](../Module06a/README.md) and the implementation notes in [Module06](../Module06/README.md). Rerun the preparation, Parquet export, race and refresh scripts locally; preserve actual output and confirm the timing method and row-count/checksum agreement.
