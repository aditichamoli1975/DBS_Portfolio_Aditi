# Module 6b — Storage Decision Record

**Status: provisional.** This is a design proposal based on the workload descriptions and the evidence currently recorded elsewhere in the portfolio. It is not a claim that every benchmark or class discussion has been completed locally. Replace provisional evidence with verified results before submission.

## Workload choices

| Workload | Candidate | Reason for the choice | Evidence available now | Main trade-off / failure concern |
|---|---|---|---|---|
| Operational sensor and job ingestion | SQLite | Transactions, constraints and idempotent writes are useful when incoming records must remain consistent. | Module 4 schema and UPSERT exercise. Recheck the local ingestion output before claiming the test passed on this machine. | A single local database file is not a multi-writer server. A failed or delayed ingest needs a replay/retry plan. |
| Large analytical reports | Parquet queried with DuckDB | Columnar storage and analytical execution suit scans and aggregations better than a row-oriented operational workload. | Module 6a benchmark artefacts. Treat the stored numbers as reference evidence until rerun and recorded with the local environment. | Export/refresh work is required; reports may be stale if refresh fails. |
| Optional vendor/device attributes | JSON within SQLite | Keeps changing metadata next to the relational device row without adding a column for every optional field. | Module 6b JSON script compares an indexed `json_extract` expression with an alternate expression. Confirm the plan locally. | JSON fields have fewer ordinary column-level guarantees; an expression index only helps matching expressions. |
| Dashboard session state | Key-value storage for exact-key access; SQLite if querying/constraints are needed | A direct key lookup is simple in a key-value model. SQLite is more flexible if sessions must be filtered, grouped or joined. | Module 6b benchmark script. Local timing and backend have not yet been recorded in this document. | Backend and timing vary by platform; a simple key-value API does not provide the same relational query facilities. |
| Multiple remote clients | A server database such as PostgreSQL | A central server is designed to serve multiple clients and coordinate concurrent transactions. | Requires the actual authorised course-server/pod observation. The local SQLite lock demonstration is not evidence for this row. | Network availability, credentials, administration and latency become part of the system. |

## If only one engine could be operated

**Provisional choice: SQLite**, because the core operational workload described here needs reliable writes, constraints, transactions and local access. It can also store JSON metadata and support ordinary relational queries.

The first capability likely to become uncomfortable is the large analytical report. The Module 6a examples suggest that DuckDB with Parquet is a better fit for repeated large scans, but I should cite the measured speed-up only after rerunning the benchmark and recording the actual output, dataset size and machine. A correct report that takes longer is a performance trade-off, not necessarily a correctness failure.

This is a workload-based compromise, not a claim that SQLite is the best engine for every part of the system.

## Decision review after the pod discussion

- Question or objection actually raised: **Add the wording from the discussion**
- Evidence or requirement challenged: **Add**
- Did the proposed design change? **Add yes/no**
- Reason for keeping or changing it: **Add the group's actual reasoning**

## Verification before submission

- [ ] Replace reference benchmark figures with local results, or label them clearly as reference data.
- [ ] Record the Python/SQLite versions and `shelve` backend for the key-value test.
- [ ] Add the actual course-server/concurrency observation, or state that it was not completed.
- [ ] Record the real pod defence and project ticket.
- [ ] Check that every numerical claim points to a reproducible output file.

## Basis and limitations

The exercise structure follows the [official HSBI Databases module materials](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/06b-polyglot-persistence.md). The operational/analytical split is a design interpretation of the course workloads. The final choice must be checked against the actual project requirements rather than treated as a universal rule.
