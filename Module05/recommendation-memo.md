# Module 5 — Engineering Recommendation

## Decision

Keep the operational maintenance data normalized and use a separate denormalized reporting table for the dashboard workload. The normalized schema is the source of truth because machine, job and part facts are stored once and can be updated without editing repeated copies. The reporting table is a read-optimised projection that can be rebuilt from the normalized tables.

## Evidence currently recorded

The current text result file records 200,000 rows in the reporting table and the following SQLite query timings:

| Query design | Recorded time |
|---|---:|
| Normalized | 121.876 ms |
| Denormalized | 88.979 ms |

In that recorded run, the denormalized query was faster for the tested report. The query plans show the normalized query joining JobPart, Part, Job and Machine, while the denormalized query can search the reporting table using its date index.

A separate write-cost output records:

| Operation | Recorded time |
|---|---:|
| Flat relation insert | 7.220 ms |
| Normalized Job + JobPart insert | 5.565 ms |
| Reporting table insert | 4.137 ms |

These are single-run timings and should not be treated as conclusive. The storage notes report a total database size of approximately 37,404 KB; table-level dbstat output was unavailable in that environment.

The update-count exercise indicates that changing the site for machine cnc-02 touches 4,000 flat rows but only one Machine row in the normalized model. That is a structural advantage of normalization even when a denormalized table is faster for a read query.

## Trade-offs

- **Normalized source:** fewer duplicated facts, safer updates, explicit relationships and foreign keys; dashboard queries need joins.
- **Denormalized report:** fewer joins and a simpler read path; repeated attributes need refreshing and may become stale.
- **Write cost:** every additional representation adds work to ingestion or refresh. The recorded single-run values need to be rerun and checked against equivalent logical operations.
- **Storage:** repeated values can increase file size, but this portfolio does not yet have reliable per-table storage figures.

## Recommendation for the workload

Maintain the normalized tables as the authoritative operational model. Rebuild the denormalized report on a schedule or after relevant source changes, and record the last successful refresh time. If the reporting workload becomes more frequent or latency-sensitive, benchmark refresh-on-write against scheduled rebuilds.

## Before submission

Run the current setup, validation, SQLite benchmark, write-cost, storage and DuckDB scripts locally. Replace historical timings with the new medians, include the run count and environment, verify that normalized and denormalized query results match, and update this recommendation if the evidence changes.
