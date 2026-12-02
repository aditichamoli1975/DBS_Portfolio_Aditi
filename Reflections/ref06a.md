# Reflection 6a — DuckDB as an Analytical Engine

> **Personal draft for Aditi to review.** The recorded benchmark values in the existing notes are reference outputs from the repository. I must rerun the scripts locally before presenting them as my own measurements.

## What I take from this module

SQLite and DuckDB are designed around different workload strengths. SQLite is useful for embedded transactional data and selective point lookups. DuckDB is designed for analytical scans and aggregations, including work directly over columnar Parquet files. Comparing them fairly means running equivalent logical queries over the same data and being explicit about the data format, cache state, run order and timing statistic.

## What the current implementation explores

The Module 6a scripts prepare a history dataset, export it to Parquet, compare analytical queries, inspect query plans, measure a point-lookup/insert boundary and compare Snappy and Zstd compression. The refresh script checks whether the analytical copy agrees with its source using row counts and checksums.

The existing notes contain a large difference between the recorded SQLite and DuckDB analytical timings, and also show that SQLite is more suitable for the single-row transactional boundary tested. Those results are not a universal ranking of engines. They need to be reproduced with interleaved runs and a median before they can support a final recommendation.

## What I still need to demonstrate

I need to run the preparation and Parquet export, execute the analytical and boundary benchmarks, and run the refresh check twice. I should preserve the actual output, verify row-count/checksum agreement, and explain which query shape benefits from columnar execution.

## Personal evidence to add

- Current SQLite/DuckDB versions and machine details: [paste]
- Interleaved benchmark runs and medians: [paste]
- Row counts and checksum comparison: [paste]
- Compression size and timing results: [paste]
- Actual peer feedback or AI verification, if it happened: [record]

## Next step

Follow the run order in [Module 6](../Module06/README.md), retain both refresh-check outputs, and update the [DuckDB notes](../Module06/duckdb-notes.md) with the local measurements.

## What I can improve next

I can strengthen the engine comparison by ensuring both systems process equivalent data and equivalent queries, recording row counts and checksums, and using interleaved repeated runs rather than relying on one timing. I should explain the important operator from EXPLAIN ANALYZE and connect it to the workload. The final recommendation should state the refresh frequency and acceptable staleness of the Parquet copy, along with file size, compression and the transactional boundary where SQLite remains more suitable.

*Suggested critical-review prompt:* [Module 6a prompt in the AI prompt bank](../docs/AI_PROMPT_BANK.md#module-6a--duckdb-parquet-and-fair-comparison).
