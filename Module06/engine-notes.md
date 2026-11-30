# Module 06 — Engine Notes (evidence)

This card-sort note uses measurements already recorded in [duckdb-notes.md](duckdb-notes.md) and the Module 06b task evidence. Add any pod-specific card answers below.

| Workload card | Engine choice | Evidence | Trade-off |
|---|---|---|---|
| Frequent operational inserts / point lookups | SQLite | [Boundary benchmark](duckdb-notes.md#task-5--boundary): SQLite 1.1 ms vs DuckDB executemany 442.9 ms for inserts; point lookups SQLite 1.1 ms vs DuckDB 646.8 ms | Local embedded; not a shared network server |
| Large analytical scan / monthly report | Parquet + DuckDB | [Race benchmark](duckdb-notes.md#task-3--the-race): dashboard 104.9× and monthly 66.6× faster than SQLite | Parquet copy must be refreshed; report can be stale |
| Flexible vendor metadata | SQLite JSON column | [JSON benchmark output](../Module06b/json_bench-output.txt): indexed json_extract uses expression index; alternate expression scans | JSON fields lack ordinary column typing and joins |
| Dashboard session by exact key | shelve or SQLite, decide from local timings | [Key-value comparison](../Module06b/kv-compare-output.txt) is environment-specific; rerun locally | shelve is simple but not relational/queryable |

## Card-sort reflection

- Most surprising result:
- Which workload would break first if forced into one engine:
- One trade-off I would explain to the pod:
