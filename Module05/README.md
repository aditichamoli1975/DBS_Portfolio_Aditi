# Module 05 – Normalization vs. Denormalization

## Overview

This module compares a normalized operational schema with a denormalized reporting table using SQLite and DuckDB.

The goal is to understand functional dependencies, normalize a relation to 3NF, deliberately denormalize a reporting table, and measure the trade-off between query performance, write cost, and storage.

## Dataset

- Source table: `flat_jobpart`
- Rows: 200,000
- Jobs: 20,000
- Machines: 50
- Parts: 10

## Files

- [`setup.py`](./setup.py) – Creates the dataset.
- [`normalize.py`](./normalize.py) – Creates the normalized tables.
- [`task2-normalize.sql`](./task2-normalize.sql) – Task 2: normalization to 3NF and integrity check.
- [`benchmark.py`](./benchmark.py) – Benchmarks normalized and denormalized dashboard queries.
- [`task3-report.sql`](./task3-report.sql) – Creates the denormalized reporting table.
- [`task3-performance.txt`](./task3-performance.txt) – SQLite dashboard query benchmark results.
- [`write_cost.py`](./write_cost.py) – Measures insert costs.
- [`task3-write-cost.txt`](./task3-write-cost.txt) – Insert benchmark results.
- [`storage.py`](./storage.py) – Measures database storage.
- [`update_count.py`](./update_count.py) – Compares update row counts.
- [`normalization-notes.md`](./normalization-notes.md) – Functional dependencies and anomaly examples.
- [`recommendation-memo.md`](./recommendation-memo.md) – Task 4 recommendation and justification.
- [`duckdb_benchmark.py`](./duckdb_benchmark.py) – DuckDB performance benchmark.
- [`task5-duckdb-results.txt`](./task5-duckdb-results.txt) – DuckDB benchmark results.
- [`validate.py`](./validate.py) – Validates normalized tables and foreign key integrity.
- [`normalize.db`](./normalize.db) – SQLite database used for the experiments.
- [`README.md`](./README.md)) – Module overview and results.
## Task 1 – Functional Dependencies and Anomalies

The functional dependencies identified in the flat relation include:

- `machine_id → site`
- `part_no → part_price`
- `job_id → machine_id`
- `job_id → technician`
- `job_id → done_on`

The composite key for a job-part record is `(job_id, part_no)`.

The flat table can cause three types of anomalies:

- **Update anomaly:** The site of a machine is repeated across many rows, so changing the site requires updating every matching row.
- **Insert anomaly:** A part cannot be recorded independently if a job-part row requires a job.
- **Delete anomaly:** Deleting the only job that uses a part can also remove the stored information about that part.

## Task 2 – Normalize to 3NF

The flat relation was decomposed into four normalized tables:

- `machine`
- `part`
- `job`
- `job_part`

The decomposition separates machine, part, and job attributes according to their functional dependencies and removes partial and transitive dependencies.

### Integrity Check

The normalized tables were validated against the original flat table.

| Table | Rows |
|---|---:|
| `flat_jobpart` | 200,000 |
| `job_part` | 200,000 |

Foreign key violations: 0

The matching row counts and successful foreign key validation confirm that the normalized job-part records preserve the original facts.

## Task 3 – SQLite Performance Benchmark

The normalized and denormalized designs were benchmarked using the dashboard query.

| Design | Average query time |
|---|---:|
| Normalized | 121.876 ms |
| Denormalized | 88.979 ms |

The denormalized dashboard query was approximately **27% faster** in this benchmark.

### Write Cost

Single-run insert measurements:

| Design | Insert time |
|---|---:|
| Flat table | 7.220 ms |
| Normalized tables | 5.565 ms |
| Reporting table | 4.137 ms |

### Update Cost

Updating the site for machine `cnc-02`:

- Flat table: 4,000 rows touched
- Normalized machine table: 1 row touched

This demonstrates how normalization reduces repeated updates to the same machine information.

### Storage

- Database file size: approximately 37,404 KB
- `dbstat` was unavailable, so per-table storage was not measured.

## Task 4 – Recommendation

The operational data should remain normalized to 3NF because this design reduces redundancy and prevents update, insert, and delete anomalies.

The dashboard can use the denormalized `report_jobpart` table because it avoids the joins required by the normalized query.

In the SQLite benchmark, the normalized query averaged 121.876 ms, while the denormalized query averaged 88.979 ms, making the denormalized query approximately 27% faster.

The denormalized design also has a write and storage cost, so it should not replace the normalized operational source of truth.

I recommend maintaining the report table as a separate reporting layer for dashboard workloads.

To prevent stale data, the report table should be refreshed through a scheduled rebuild or updated whenever relevant source data changes.

A scheduled rebuild is a practical option for this workload because it keeps the refresh process simple and avoids complex synchronization logic.

## Task 5 – DuckDB Benchmark

The normalized and denormalized query designs were also compared using DuckDB.

| Design | Average query time |
|---|---:|
| Normalized | 20.157 ms |
| Denormalized | 10.426 ms |

The denormalized query was approximately **48.3% faster** in the DuckDB benchmark.

## Conclusion

Normalization is important for maintaining consistent operational data and reducing update anomalies.

Denormalization can improve analytical query performance when repeated joins become expensive.

The recommended design is to keep the operational schema normalized and use a separate denormalized reporting table for dashboard queries.

The reporting table should be refreshed periodically or after relevant source data changes to prevent stale information.

## Notes

Pod discussion notes should be added to `normalization-notes.md` after the actual discussion.
