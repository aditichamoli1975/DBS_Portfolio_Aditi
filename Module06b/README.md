# Module 06b — Polyglot Persistence & the Decision

Evidence for Module 6b is organized by the three tasks in the course assignment.

- [Task 1 — The Boundary](lab.md#task-1--the-boundary): analysis of server trade-offs plus a reproducible SQLite writer-lock fallback in [concurrency_sqlite.py](concurrency_sqlite.py). The fallback is not a substitute for recording the actual shared-server/pod observation.
- [Task 2 — The Shape](lab.md#task-2--the-shape): JSON query plans, explanation, and key-value comparison.
- [Task 3 — The Decision](decision-record.md): workload decision record and one-engine defence.
- [Project ticket](project-ticket.md): ticket template; fill in the actual class ticket.
- [Reflection 06b](../Reflections/ref06b.md): reflection prompt.
- [One-command local runner for Windows PowerShell](run_local.ps1)
- [JSON benchmark](json_bench.py) and [captured query-plan output](json_bench-output.txt)
- [Key-value benchmark](kv_compare.py), [captured timing output](kv-compare-output.txt), and [backend note](shelve-backend.txt)

## Status

The analysis, runnable scripts, decision rationale, and portfolio structure are drafted and committed. The JSON and key-value outputs currently include reference/example runs from a separate environment; rerun locally and replace the timing output before submission. The remaining personal evidence is limited to:
1. actual server/pod connection and concurrency observation (or clearly state that the SQLite fallback was used; the fallback script is ready);
2. local benchmark output;
3. actual pod defence question and response;
4. real ticket details and your own reflection.

Do not commit passwords or shared server credentials.

## What makes the final engine choice defensible

Module 6b is the decision stage, not simply another benchmark. I separate the evidence into (1) the workload and its consistency needs, (2) the behaviour actually observed, and (3) the reason for selecting or rejecting an engine. SQLite's writer-lock exercise is a local fallback for understanding contention; it must not be presented as an observation of the course's shared server.

For each choice, the decision record should identify the exact test, environment and limitation. If the class server or pod exercise was not available, I will state that plainly and use the local fallback only for the narrower question it can answer. This keeps the conclusion useful without overstating the evidence.


## Decision record quality check

Before finalising the engine decision, make sure the record distinguishes:

1. **Requirement:** read/write mix, data volume, freshness, concurrency and consistency expectations.
2. **Evidence:** the exact script or query run, environment, observed output and repeat count.
3. **Limitation:** what the experiment did not test (for example, a local SQLite lock test is not a measurement of a remote PostgreSQL server).
4. **Decision:** the selected engine and why its trade-offs fit the stated workload.
5. **Operational consequence:** backup, refresh, deployment and failure-recovery implications.

A decision supported by a small, well-described experiment is more defensible than a broad claim based on a single timing. If a course server or group discussion did not happen, leave the corresponding evidence item open rather than filling it with an invented observation.
