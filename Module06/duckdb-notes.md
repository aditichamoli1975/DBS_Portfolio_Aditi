## Task 3 — The Race

I benchmarked the dashboard and monthly analytical queries
using SQLite and DuckDB over 2 million rows.

| Query | SQLite median | DuckDB median | Speedup |
|---|---:|---:|---:|
| Dashboard | 2746.5 ms | 26.2 ms | 104.9x |
| Monthly | 3740.8 ms | 56.2 ms | 66.6x |

DuckDB was significantly faster for both analytical queries.
The dashboard query was about 104.9 times faster, while
the monthly query was about 66.6 times faster.

This supports using DuckDB and Parquet for analytical
reporting rather than running large aggregation queries
against the operational SQLite database.
## Task 4 — Query Plan

DuckDB's EXPLAIN ANALYZE showed that the query scanned
2,000,000 rows from one Parquet file across 17 row groups.

The projection operator kept only four required columns:
machine_id, site, technician, and part_price.

The HASH_GROUP_BY operator grouped the data and produced
350 result rows while calculating SUM(part_price).

SQLite's query plan showed a full table scan and a
temporary B-tree for GROUP BY.

This illustrates how DuckDB scans columnar Parquet data
and performs analytical aggregation, while SQLite uses
a temporary structure for grouping.
## Task 5 — Boundary

N = 1,000

| Operation | SQLite | DuckDB (executemany) |
|---|---:|---:|
| Inserts | 1.1 ms | 442.9 ms |
| Point lookups | 1.1 ms | 646.8 ms |

DuckDB executemany improved insertion time compared with
single-row inserts, but SQLite remained much faster for
small row-oriented operations. DuckDB is designed for large
analytical workloads, while SQLite is better suited to
frequent small inserts and point lookups.
## Task 6 — Decide

Decision:
- Keep operational writes and point lookups in SQLite.
- Move large analytical reporting queries to Parquet and DuckDB.
- Refresh the Parquet report from SQLite using the refresh script.

Evidence:
- Dashboard query: SQLite 2746.5 ms, DuckDB 26.2 ms (104.9x faster).
- Monthly query: SQLite 3740.8 ms, DuckDB 56.2 ms (66.6x faster).
- Parquet size: 2.33 MB with Snappy; 1.38 MB with Zstd.
- Zstd saves approximately 0.94 MB (40.3%).

Boundary:
SQLite remains the better choice for frequent inserts and point lookups.
DuckDB is intended for analytical scans, not row-by-row operational work.

Refresh risk:
If the Parquet copy becomes stale, reports may show outdated data.
The refresh process should run regularly and its success should be monitored.
## Task 7 — Refresh and idempotence

First run:

```text
rows=2000000 checksum=21000000.00 parquet_mb=2.47 elapsed_ms=6069.3
SQLite: rows=2000000, checksum=21000000.00 | Parquet: rows=2000000, checksum=21000000.00
CHECK OK

Second run: 

rows=2000000 checksum=21000000.00 parquet_mb=2.47 elapsed_ms=5847.4
SQLite: rows=2000000, checksum=21000000.00 | Parquet: rows=2000000, checksum=21000000.00
CHECK OK
