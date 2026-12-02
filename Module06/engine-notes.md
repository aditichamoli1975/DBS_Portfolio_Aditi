# Module 6 — Engine Selection Notes

This page is a framework for the card-sort discussion. Fill the evidence column from the local Module 6a and 6b experiments; do not carry over timings from another environment.

| Workload | Candidate | Evidence to use | Trade-off to discuss |
|---|---|---|---|
| Frequent operational writes and point lookups | SQLite | Local insert and lookup results from [boundary.py](boundary.py) | Embedded and simple, but not a shared multi-client server |
| Large analytical scan and grouped report | Parquet + DuckDB | Equivalent query results, medians and plans from [duckdb-notes.md](duckdb-notes.md) | Analytical copy must be refreshed and may be stale |
| Flexible optional metadata | JSON in SQLite | Local query plans from [Module 6b JSON benchmark](../Module06b/json_bench.py) | Flexible shape, but weaker column-level typing and joins |
| Exact-key session state | shelve or SQLite | Local timing and backend from [Module 6b key-value benchmark](../Module06b/kv_compare.py) | Key-value access is simple; relational queries are less direct |
| Shared concurrent application access | Server database | Actual course-server/pod observation in [Module 6b lab notes](../Module06b/lab.md) | Network, credentials and administration become part of the system |

## Card-sort reflection

- Most surprising measured result: **Add after the local runs**
- Workload that would suffer most if forced into one engine: **Add**
- Question or objection raised by the pod: **Not recorded yet**
- Trade-off I can now explain clearly: **Add after the discussion**

The point of the exercise is to match an engine to the access pattern and operating constraints, not to rank database products in general.
