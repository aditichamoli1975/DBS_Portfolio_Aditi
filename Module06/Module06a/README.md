# Module 06a — Analytical Database Performance

## Overview

This module explores analytical database performance and data storage optimization using SQLite, DuckDB, and Parquet.

The goal is to understand how analytical workloads can benefit from column-oriented storage, efficient query execution, compression, and data preparation strategies.

The experiments use a large historical dataset and compare different approaches to processing and storing analytical data.

## Objectives

- Prepare and transform data for analytical workloads.
- Convert data into Parquet format.
- Compare query performance across different analytical approaches.
- Explore the impact of compression on storage size.
- Measure performance improvements and validate the results.
- Understand the trade-offs between data storage formats and query engines.

## Experiments and Results

### Analytical Query Performance

The analytical workload was tested using a historical dataset containing approximately **2 million rows**.

The benchmark results showed substantial performance improvements when using DuckDB for analytical queries:

| Workload | Performance Improvement |
|---|---:|
| Dashboard queries | ~104.9× faster |
| Monthly analytical queries | ~66.6× faster |

These results demonstrate the benefits of using an analytical database engine for workloads involving aggregations and large-scale data processing.

### Parquet and Compression

The dataset was also converted into Parquet format to evaluate columnar storage and compression.

The compressed Parquet output using Zstandard (Zstd) was approximately **40.3% of the size of the Snappy-compressed output** in the tested workload.

This experiment illustrates how the choice of compression algorithm can significantly affect storage requirements.

## Project Files

| File | Description |
|---|---|
| `prepare.py` | Prepares the data for analytical experiments. |
| `to_parquet.py` | Converts the prepared data into Parquet format. |
| `race.py` | Runs the analytical performance comparison. |
| `boundary.py` | Benchmarks insert and lookup operations. |
| `compress.py` | Compares Parquet compression approaches. |
| `refresh.py` | Refreshes and validates the analytical data. |
| `plan.py` | Contains planning and analytical query work. |
| `duckdb-notes.md` | Notes about DuckDB and the analytical database experiments. |
| `memo.md` | Records decisions and findings from the experiments. |

## Reproducibility

The scripts are intended to be run from the project environment with the required Python packages installed.

Generated databases, Parquet files, and other large benchmark outputs are excluded from version control. Run the preparation scripts first to generate the required local data before executing the benchmarks.

Benchmark results may vary depending on hardware, operating system, data availability, and system load.

## Key Takeaways

- Analytical workloads benefit from database engines designed for columnar and vectorized processing.
- Parquet provides an efficient format for analytical data storage.
- Compression can reduce storage requirements considerably.
- Performance comparisons should use consistent datasets and repeatable measurements.
- Query performance and storage efficiency should be evaluated together when choosing an analytical data architecture.

## Status

Module 06a analytical database experiments and benchmarks completed.
