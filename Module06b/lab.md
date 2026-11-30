# Module 06b — Lab Evidence

This lab file contains the analysis supported by the repository's benchmark outputs. The shared PostgreSQL/pod experiment is left as a short personal observation because it must reflect what happened in your session.

## Task 1 — The Boundary

### Connection and query — fill from your class session
- Server/database connection tested (do not include credentials): **TODO**
- Query result / inserted row: **TODO**

### Concurrency
- Two-writer test or SQLite fallback used: **SQLite fallback script provided in concurrency_sqlite.py; run it locally if you did not observe the instructor demo.**
- What happened to writer 1: **Expected in the fallback: writer 1 holds BEGIN IMMEDIATE and completes its update after commit.**
- What happened to writer 2: **Expected in the fallback: writer 2 gets a database is locked error while writer 1 holds the write lock.**
- Result / observed lock or wait: **This describes SQLite's reproducible fallback, not a claim that you personally ran the PostgreSQL pod test. Add your actual server observation above if you did it.**

### Three observations (based on the course task's local-vs-remote comparison)
1. **Easier with the server:** multiple clients can connect to one shared database without passing around a database file.
2. **Harder with the server:** connection setup, credentials, network latency, and server operations are now part of the system.
3. **New failure mode:** a network/server outage prevents every client from reaching the shared database; local embedded SQLite does not depend on a separate database server.

## Task 2 — The Shape

### JSON query plans
The benchmark output is linked in [json_bench-output.txt](json_bench-output.txt).

- Indexed expression: SEARCH device USING INDEX ix_device_vendor (<expr>=?)
- Alternate ->> expression: SCAN device

**Why does ->> lose the expression index?**  
SQLite expression indexes are matched to the query expression; json_extract(meta, '$.vendor') and meta ->> 'vendor' are not the same expression, so the index is not selected.

### JSON vs. key-value vs. relational
- **JSON metadata buys:** optional vendor fields can evolve without adding a new table column; metadata stays beside the relational machine row.
- **JSON metadata costs:** weaker per-field typing and joins; an expression index only helps the matching path/expression.
- **Key-value session lookup buys:** direct get/set by one session key with a simple access pattern.
- **Key-value session lookup costs:** not naturally suited to SQL aggregations or querying across session values.
- **Why this differs from a relational table:** relational tables have declared columns and are better for joins/constraints across structured attributes; JSON is a flexible document inside a relational row, while key-value storage centers on exact-key access.

### Key-value benchmark
Reference run: [kv-compare-output.txt](kv-compare-output.txt). These timings are from a separate environment and are not your local measurement.

- shelve: set 3.809 s; get 0.095 s
- SQLite: set 0.030 s; get 0.085 s
- Backend note: [shelve-backend.txt](shelve-backend.txt) reports dbm.sqlite3 for that environment.

**Choice:** For a dashboard that only reads/writes a session by exact key, a key-value store is a natural fit. For this course's workload, I would choose SQLite if I also need cross-session queries, constraints, or transactions; the sample timings show SQLite's bulk set was faster in that environment, while get times were close.

**One thing SQLite can do that shelve cannot conveniently do:** query across all sessions, e.g. count users whose saved filter is city 2, using SQL.

## Task 3 — The Decision

See the completed [decision-record.md](decision-record.md). The operational/analytical split is backed by Module 06a measurements; the remaining personal pod-defense fields are marked there.
