# Reflection 6a — DuckDB as an Analytical Engine

> **Personal draft for Aditi to review.** The benchmark notes contain placeholders rather than reference timings. Rerun the scripts locally before adding any measurements.

## What I take from this module

SQLite and DuckDB are designed around different workload strengths. SQLite is useful for embedded transactional data and selective point lookups. DuckDB is designed for analytical scans and aggregations, including work directly over columnar Parquet files. Comparing them fairly means running equivalent logical queries over the same data and being explicit about the data format, cache state, run order and timing statistic.

## What the current implementation explores

The Module 6a scripts prepare a history dataset, export it to Parquet, compare analytical queries, inspect query plans, measure a point-lookup/insert boundary and compare Snappy and Zstd compression. The refresh script checks whether the analytical copy agrees with its source using row counts and a rounded aggregate sum. An aggregate sum is a consistency check for this fixture, not a cryptographic checksum and not proof that every row is identical.

The notes contain placeholders rather than inherited timing figures. The revised scripts compare equivalent analytical results with interleaved runs and medians, and separately test the single-row transactional boundary. Reproduce those measurements locally before they support a final recommendation.

## What I still need to demonstrate

Run the preparation and Parquet export, execute the analytical and boundary benchmarks, and run the refresh check twice. Preserve the actual output, verify row-count and aggregate-sum agreement, and explain which query shape benefits from columnar execution.

## Personal evidence to add

- Current SQLite/DuckDB versions and machine details: [paste]
- Interleaved benchmark runs and medians: [paste]
- Row counts and aggregate-sum comparison: [paste]
- Compression size and timing results: [paste]
- Actual peer feedback or AI verification, if it happened: [record]

## Next step

Follow the run order in [Module 6](../Module06/README.md), retain both refresh-check outputs, and update the [DuckDB notes](../Module06/duckdb-notes.md) with the local measurements.

## What I can improve next

Strengthen the engine comparison by ensuring both systems process equivalent data and equivalent queries, recording row counts and aggregate sums, and using interleaved repeated runs rather than relying on one timing. Explain the important operator from EXPLAIN ANALYZE and connect it to the workload. The final recommendation should state the refresh frequency and acceptable staleness of the Parquet copy, along with file size, compression and the transactional boundary where SQLite remains more suitable.

*Suggested critical-review prompt:* [Module 6a prompt in the AI prompt bank](../docs/AI_PROMPT_BANK.md#module-6a--duckdb-parquet-and-fair-comparison).
