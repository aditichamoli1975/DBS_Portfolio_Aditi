# Module 6a — The Analytical Engine (DuckDB)

This index aligns the existing Module 6a work with the official [Module 6a brief](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/06a-duckdb-analytical-engine.md).

The scripts are currently stored in `Module06/` to preserve the existing repository layout. Nothing has been moved or deleted.

| Course evidence | Existing file |
|---|---|
| Prepare the historical dataset | [prepare.py](../Module06/prepare.py) |
| Convert data to Parquet | [to_parquet.py](../Module06/to_parquet.py) |
| SQLite vs. DuckDB benchmark | [race.py](../Module06/race.py) |
| Query-plan experiment | [plan.py](../Module06/plan.py) |
| Insert/lookup boundary | [boundary.py](../Module06/boundary.py) |
| Compression comparison | [compress.py](../Module06/compress.py) |
| Refresh/validation pipeline | [refresh.py](../Module06/refresh.py) |
| Notes and measurements | [duckdb-notes.md](../Module06/duckdb-notes.md) |
| Decision memo | [memo.md](../Module06/memo.md) |
| Existing overview | [Module06 README](../Module06/README.md) |

Before submission, rerun the scripts locally and verify row counts/checksums, Parquet and SQLite file sizes, repeated benchmark timings and spread, the dominating `EXPLAIN ANALYZE` operator, and the decision memo. Add [Reflections/ref06a.md](../Reflections/ref06a.md) in your own words.

## Decision criteria for this portfolio

The analytical-engine comparison is useful only when the workload is stated clearly. I treat SQLite as the operational baseline and evaluate DuckDB over columnar files for larger analytical scans. The comparison therefore focuses on equivalent outputs, query-plan operators, repeated timings, file size and the cost of refreshing the analytical copy.

A fast scan alone is not enough to select an engine. The final explanation should also state how fresh the Parquet data is allowed to be, how it is rebuilt, and whether the workload includes frequent single-row writes. Those are the trade-offs I will use when connecting the benchmark back to the WeatherSense project.
