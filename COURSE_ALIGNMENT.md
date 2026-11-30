# Alignment with the HSBI Databases course

**Reference documents**
- [Course workbook](https://github.com/iotempire/iotempire-teaching/tree/main/full-classes/hsbi-databases-10d)
- [Module index and session roadmap](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/00-index.md)
- [Syllabus and assessment](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/syllabus.md)

## Overall result

The repository covers the main technical themes in Modules 2–6 and contains substantial code, SQL, and experiment output. It was **not yet fully aligned** with the current course workbook: Module 1's required evidence was incomplete, Module 6a was stored under a different folder name, the final-project arc was not represented in this repository, and several reflection/personal-evidence items still need attention.

This page distinguishes files that exist from work that must still be run, checked, or written personally. A file's presence does not by itself prove that its learning goal has been achieved.

## Course assessment at a glance

The syllabus describes project work (20 points), not a written exam:
- **11 points:** core technologies and lab challenges in Modules 1–6 (1 point for Module 1; 2 points each for Modules 2–6, with 6a and 6b together making Module 6).
- **4 points:** reflections and engineering decision log.
- **5 points:** final project (team work plus presentation and individual discussion).

The module learning goals are the contract. The evidence suggested in each module is not a rigid checklist; an alternative artefact is acceptable when it clearly demonstrates the same learning goal.

## Module-by-module mapping

### Module 1 — Introduction & Local-First Foundations

**Existing:** [Module01 README](Module01/README.md).

**Repository access:** this repository is currently private. The syllabus requires the portfolio to be public or readable by the instructor. If you keep it private, add the instructor as a GitHub collaborator using the address provided in the LMS; I have not changed the visibility.

**Still to complete or verify:** story seed; SQL Island answers and progress evidence; committed `pyproject.toml` and `uv.lock`; `uv-check.py` output; SQLite shell capture and SQL dump; telemetry generator/loader and actual row-count/file-size/query results; LLM prompt, generated SQL, actual `EXPLAIN QUERY PLAN`, and a short verification note. Confirm instructor collaborator and first descriptive commits in GitHub settings/history.

### Module 2 — Data Contracts & Reading Legacy Schemas

**Existing:** [Module02](Module02/README.md), cardinality SQL/results, integrity-defect SQL/results, ER diagram, Pydantic/SQLAlchemy contract and emitted DDL, inheritance SQL/results.

**Still to complete or verify:** the study/pod log; a reproducible legacy-schema setup script or clearly documented source database; a concise ER audit that states entities, attributes, cardinalities, and the five defects with production impact; confirm the contract rejects invalid inputs. Add only genuine pod-discussion notes and your own reflection details.

### Module 3 — LLM-Assisted SQL & Query Profiling

**Existing:** [Module03](Module03/README.md), setup SQL, dashboard query/results, benchmark scripts/results, injection demonstration, relational-algebra notes, and SQL notes.

**Still to complete or verify:** keep the LLM prompt and its generated SQL alongside your independently checked plan; confirm benchmark results use repeated runs and report the method (the brief asks for a median of at least three runs); verify the injection demonstration and parameterized fix; make sure the algebra expression and reflection explicitly explain how AI output was checked.

### Module 4 — Data Integrity, Constraints & Edge Triggers

**Existing:** [Module04](Module04/README.md), schema/setup, acceptance and foreign-key evidence, ingestion/UPSERT scripts, trigger DDL/demo/tests, trigger-cost output, and access-control notes/scripts.

**Still to complete or verify:** capture the exact rejection/error evidence for each constraint; confirm the ingestion is idempotent by showing the row count after two runs; retain the trigger-produced alarm/audit rows and measured trigger cost; demonstrate the read-only boundary. Add a personal reflection for this block if required by the teaching schedule.

### Module 5 — Normalization vs. Denormalization Benchmarking Studio

**Existing:** [Module05](Module05/README.md), normalization notes and scripts, SQL, read benchmark, write-cost experiment, DuckDB comparison notes, and recommendation memo.

**Still to complete or verify:** make sure the setup script reproducibly creates the intended approximately 200,000-row source; include the functional dependencies and anomaly examples; include both normalized and denormalized DDL, row-count/integrity checks, query plans, measured read/write/storage results, and a recommendation grounded in your own measurements. The `Module05/task5.duckdb` binary was not copied into this repository; rebuild it from the script rather than committing a generated database file. Add the relevant personal reflection.

### Module 6a — The Analytical Engine (DuckDB)

**Existing:** scripts and notes are in [Module06](Module06/README.md), with an overview in [Module06/Module06a](Module06/Module06a/README.md).

**Path difference:** the course calls this block **Module06a**; the scripts currently live directly in `Module06/`. [Module06a/README](Module06a/README.md) is an index to the existing files, so the work is discoverable without moving or deleting anything.

**Still to complete or verify:** rerun the preparation, Parquet conversion, benchmark, query-plan, boundary, and refresh scripts locally; record row-count/checksum agreement, file sizes, repeated timing method and spread, and your own decision memo. Add `Reflections/ref06a.md`.

### Module 6b — Polyglot Persistence & the Decision

**Existing:** [Module06b](Module06b/README.md), JSON and key-value benchmark scripts, captured outputs, lab notes, concurrency fallback, and decision-record draft.

**Still to complete or verify:** rerun benchmark scripts in your own environment and replace reference/example outputs; record the actual shared-server/pod observation (or clearly state that the SQLite fallback was used); complete the one-engine decision and defence; add real project-ticket details and your own `Reflections/ref06b.md`.

### Module 7 — Final Project

The course's final project is a local-first database application built by a Project Team. The WeatherSense project is deliberately kept separate from the technical module folders and is linked from [Module07](Module07/README.md).

**Still to verify against the syllabus:** story/stakeholder, team roles and individual contribution, charter/backlog/requirements, schema with FK and CHECK plus trigger or generated column, reproducible real-data ingestion, query and interface, benchmark/query-plan evidence, injection self-test, AI log, rebuild instructions, report, demo plan, and individual presentation contribution.

## Reflection and decision-log coverage

The repository currently contains `ref01.md`, `ref02.md`, `ref03.md`, and `ref06b.md`. The latter still contains TODO prompts. Check the course's block schedule and ensure the required entries are completed in your own words; the module briefs also point to `ref04.md`, `ref05.md`, `ref06a.md`, and the final-project reflection `ref07.md`.

Do not invent personal experiences, pod discussions, timings, or results to fill gaps. A short honest note that an experiment is still pending is better evidence than an unverified claim.
