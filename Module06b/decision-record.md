# Module 06b — Storage Decision Record

Decision for Kortmann, based on the course measurements in Module 06a and the completed Module 04 integrity work. For Module 06b, replace the marked sample/reference timings with the local run before submission.

| Workload | Engine | Why | Evidence | Cost accepted | What breaks if stale/missing? |
|---|---|---|---|---|---|
| Month-end report over two years | Parquet + DuckDB | Columnar scan and aggregation are much faster than the operational row store; the operational writer remains free | Module 06a: 2M-row dashboard SQLite 2746.5 ms vs DuckDB 26.2 ms (104.9×); monthly 3740.8 ms vs 56.2 ms (66.6×); refresh checks passed twice | Scheduled export and a stale reporting copy | Rebuild Parquet from SQLite; report shows last successfully refreshed data |
| Sensor/job ingest, every 30 s, crash must not lose rows | SQLite | Transactional writes, constraints, and idempotent UPSERT protect operational records | Module 04: unique (sensor_id, ts) plus UPSERT; ingestion was run twice and total remained 4 rows; invalid values/references rejected by constraints | Single-machine writer coordination; not a shared network server | A failed transaction rolls back; restore/replay source CSV or retry idempotently |
| Vendor metadata that gains fields | SQLite JSON column with json_valid and expression index | Keeps metadata beside relational machine rows; new optional fields need no table migration; index supports the exact vendor path | Module 06b JSON benchmark: json_extract(meta,'$.vendor') plan uses ix_device_vendor; alternate ->> expression shows table scan | JSON values lack normal per-field column typing; index is expression-specific | Missing/invalid metadata is rejected by CHECK; unindexed paths may scan |
| Dashboard session state | Key-value store for exact-key get/set; choose SQLite if session analytics/transactions are required | Access pattern is one key at a time; simple KV is appropriate. SQLite adds SQL queries and constraints | KV sample run (20,000 keys): shelve set 3.809 s/get 0.095 s; SQLite set 0.030 s/get 0.085 s. These are environment-specific reference timings, not user's local measurement. shelve backend in sample was dbm.sqlite3. | KV has no convenient relational queries; shelve backend/platform behavior varies | Expired or missing session means user must sign in/reselect filters; keep sessions short-lived |
| *(optional)* Concurrent users on the network | PostgreSQL server | Central server supports multiple clients and coordinates conflicting writes | Course Task 1 design: two clients update one row; record the actual wait/lock outcome in lab.md. This row is a design choice until your pod test is recorded. | Network latency, credentials/operations, and server availability become dependencies | Server outage/partition makes clients unable to reach the shared database |

## If Kortmann could run only one engine, which would it be — and what would break first?

**Choice: SQLite.** It is the strongest single-engine compromise for Kortmann's operational workload: reliable ingest, constraints, UPSERT, local access, JSON metadata, and key lookups. The measured Module 06a boundary shows that it is much faster than DuckDB for small row-oriented inserts and point lookups (SQLite 1.1 ms vs DuckDB 442.9 ms for 1,000 inserts; 1.1 ms vs 646.8 ms for point lookups).

**What breaks first:** the two-year analytical report. Module 06a measured DuckDB + Parquet at 66.6×–104.9× faster for the report queries. If forced to use SQLite alone, the report remains correct but takes substantially longer and competes with operational work.

## Pod defence — complete after discussion

- Challenge/question from the other pod: **TODO — add the actual question.**
- What changed after the defence: **TODO — record whether a row changed.**
- Why it changed (or why the original decision stayed): **TODO — add the pod's reason.**

## Completion check

- [x] Required workloads have a proposed engine and supporting course evidence.
- [x] “Only one engine” line is defended with Module 06a measurements.
- [ ] Replace the KV reference timings with local timings.
- [ ] Record the actual Task 1 server/concurrency observation.
- [ ] Add real pod defence notes and whether a row changed.
