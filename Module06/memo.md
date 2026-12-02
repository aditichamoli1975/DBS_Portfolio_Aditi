# Decision Memo — Analytical Reporting Copy

**To:** Lea Winter and Yasmin Kaya  
**Subject:** Separating analytical reporting from operational writes  
**Status:** Provisional until the local benchmark and refresh checks are recorded.

## Recommendation

Keep operational maintenance records in SQLite and create a Parquet reporting copy for large analytical scans. Use DuckDB to query that copy. This separates two different access patterns: small, frequent writes and point lookups on one side; repeated scans and grouped aggregations on the other.

The recommendation is based on the workload shape, not on a claim that one engine is universally faster. The benchmark results in [duckdb-notes.md](duckdb-notes.md) must be filled in from a fresh local run before the memo makes a numerical performance claim.

## Why keep two representations?

SQLite remains the source of truth because it supports the transactional changes made by the operational application. Parquet is a derived analytical snapshot: it can be scanned by columns and queried by DuckDB without making the reporting workload compete with operational writes.

The additional copy has a cost. It consumes storage, must be rebuilt, and can become stale. The application therefore needs a defined refresh schedule and a visible record of the last successful refresh.

## Refresh and verification

The refresh script exports the SQLite reporting table, writes a new Parquet file and can compare row count and rounded SUM(part_price). Those checks can reveal missing/extra rows and some value changes.

They are not a cryptographic checksum. Two different datasets can have the same row count and aggregate sum. The check also cannot prove freshness; a perfectly consistent copy may still be yesterday's copy. A production version should track a refresh timestamp and, where required, use stronger row-level or partition-level validation.

## Evidence needed before final approval

- [ ] Equivalent SQLite and DuckDB query results.
- [ ] Interleaved repeated timings and medians for both analytical queries.
- [ ] Query-plan evidence explaining the dominant work.
- [ ] Insert and point-lookup boundary measurements for both engines.
- [ ] Parquet compression result with row-count and aggregate verification.
- [ ] Two successful refresh --check runs and the actual outputs.

If the local results do not show a meaningful analytical benefit, or if the required freshness cannot be maintained, the extra Parquet copy should not be introduced merely because it is a different technology.

## Decision after measurement

Complete this section after the benchmark and pod discussion:

- Measured result that most affected the choice: **Add**
- Freshness requirement agreed for the application: **Add**
- Final decision and reason: **Add**
