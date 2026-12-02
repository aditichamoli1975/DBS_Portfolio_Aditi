# Module 5 — Design Recommendation

## Recommendation

Keep the normalized relations as the authoritative maintenance data and treat the denormalized report as a derived read model for a specific dashboard workload.

The normalized representation stores each machine's site and each part's price once. It also makes the relationships between jobs and parts explicit. This is the safer place to apply operational changes. A report table can reduce join work for a repeated analytical query, but it duplicates attributes and must be refreshed reliably.

## What would justify the report table?

I would keep the additional reporting representation only if all of the following hold:

1. The dashboard query is important enough that the join cost matters.
2. The normalized and denormalized query forms return the same grouped values.
3. Repeated local measurements show a meaningful read benefit.
4. The refresh process has a clear schedule or trigger and a way to identify stale data.
5. The extra storage and write/refresh work are acceptable for the application.

A faster query in one run is not sufficient. The comparison should use the same fixture, equivalent predicates and output, repeated runs, and a stated warm-up approach.

## Current evidence status

The scripts are prepared, but the result files have been cleared of historical figures that were not generated in the current local environment. The following evidence must be added after a fresh run:

- SQLite normalized-versus-reporting query samples and query plans;
- write-cost samples using the same trial count and commit conditions;
- database size and any available per-object allocation;
- DuckDB results for the same logical query and data volume;
- confirmation that the compared query results are equivalent.

Until those outputs are available, the recommendation is a reasoned design proposal, not a measured performance conclusion.

## Risks and operating rules

- The normalized tables remain the source of truth.
- The report must be reproducible from those tables.
- The portfolio should record the last successful refresh or rebuild.
- If a refresh fails, the report should be rebuilt rather than manually patched.
- Storage and write costs should be considered alongside read latency.
- If the report's freshness requirement becomes stricter, the refresh strategy must be reconsidered.

## Decision after measurement

After the local runs, compare the actual read benefit with refresh cost, write amplification and storage. If the read improvement is small or the freshness requirement makes maintenance difficult, keep the normalized schema and run the report query directly. If the measured gain is material and the projection can be rebuilt safely, retain it as a separate read model.

The workload and exercise structure follow the [official HSBI Databases Module 5 instructions](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/05-normalization-vs-denormalization.md).
