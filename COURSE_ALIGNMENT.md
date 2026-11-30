# Course Alignment and Evidence Review

This document maps the portfolio to the official HSBI Databases workbook and syllabus. It distinguishes implementation files, recorded results, local work still to run, and personal evidence that only the author can provide.

## Authoritative course sources

- [Official module index and roadmap](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/00-index.md)
- [Official syllabus and assessment](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/syllabus.md)
- [Official course workbook](https://github.com/iotempire/iotempire-teaching/tree/main/full-classes/hsbi-databases-10d/modules)

The module learning goals are the assessment contract. Suggested evidence lists are guidance; an equivalent artefact is acceptable when it demonstrates the same goal.

## Assessment structure

The syllabus defines 20 points of project work:

| Component | Points | Evidence |
|---|---:|---|
| Modules 1–6 | 11 | 1 point for Module 1; 2 points each for Modules 2–6. Modules 6a and 6b together make Module 6. |
| Reflections and engineering decision log | 4 | Four teaching-block entries; Module 6 is represented by ref06a and ref06b. |
| Final project | 5 | Story, architecture and plan (3 points), plus demo and individual discussion (2 points). |
| **Total** | **20** | Pass threshold: 14 points. |

There is no written examination. The portfolio is the technical project report, and the final project presentation and individual discussion are part of the assessment.

## Module-by-module evidence

### Module 1 — Introduction and Local-First Foundations

**Available in this branch:** personal Module 1 overview; Python 3.14 pin; project dependency declaration; environment-check script; first SQLite database; deterministic campus telemetry generator; CSV loader; shell walkthrough; SQL Island progress record; rolling-average SQL; story-seed worksheet; AI-verification worksheet; and a telemetry run-record template.

**Still required from the author:** run the environment check and all scripts locally; generate and record the actual database row count, size and timing; capture the SQLite shell tour and query-plan output; complete SQL Island and record the actual level reached; complete the named-person story and personal relevance; record the actual LLM prompt and verification. Generate and commit uv.lock after running uv lock or uv sync.

### Module 2 — Data Contracts and Legacy Schema Audits

**Available:** cardinality SQL and results; integrity-defect queries; ER diagram; Pydantic/SQLAlchemy contract; generated DDL; and EER inheritance SQL/results.

**Still required:** rerun the scripts and preserve the actual output; finish the personal study log with sources and two ER examples; explain the business impact of the defects; verify that application validation and database constraints reject the intended invalid values; add only genuine pod discussion and feedback.

### Module 3 — LLM-Assisted SQL and Query Profiling

**Available:** multi-table dashboard query, query results and plan; repeated benchmark script and recorded medians; single-day index comparison; SQL injection demonstration; and relational-algebra notes.

**Still required:** record the actual LLM prompt and generated SQL if an assistant was used; independently check the output, plan and edge cases; rerun the benchmarks locally and confirm the method uses at least three runs and a median; explain that the index configurations in the saved dashboard benchmark are cumulative; preserve the local injection test output.

### Module 4 — Data Integrity, Constraints and Edge Triggers

**Available:** schema and acceptance tests; CHECK, NOT NULL, primary-key and STRICT rejection evidence; foreign-key test; CSV ingestion with UPSERT; trigger definitions and tests; trigger-cost measurement; and read-only access notes.

**Still required:** rerun from a clean database; capture the two-run ingestion count; confirm the alarm and audit rows; rerun the trigger-cost benchmark and record the local environment; verify the read-only connection; check that foreign keys are enabled on every relevant connection.

### Module 5 — Normalization vs. Denormalization

**Available:** normalization notes, setup and decomposition scripts, functional dependencies, integrity validation, normalized/denormalized query benchmarks, write-cost output, DuckDB comparison and a recommendation memo.

**Recorded results to re-check:** the current text output records 200,000 report rows, a normalized query average of 121.876 ms and a denormalized query average of 88.979 ms. A separate write-cost output records flat, normalized and reporting-table insert times. These values are historical artefacts, not guaranteed results on the current machine.

**Still required:** rebuild the data from scripts; confirm candidate keys and functional dependencies against the course relation; rerun read and write measurements; record database/table sizes where supported; verify that normalized and denormalized queries return equivalent results; update the recommendation using the new measurements. The generated DuckDB/SQLite files should remain local and should not be committed.

### Module 6a — The Analytical Engine (DuckDB)

**Available:** SQLite preparation, Parquet export, DuckDB/SQLite analytical query comparison, query-plan notes, boundary benchmark, compression comparison, refresh script and checksum/row-count checks.

**Recorded results to re-check:** the existing notes report a two-million-row analytical comparison and SQLite/DuckDB timings. The same notes report that SQLite is faster for small inserts and point lookups. These figures must be tied to a fresh local run before being used as final evidence.

**Still required:** rerun preparation, export, interleaved benchmark, EXPLAIN ANALYZE, boundary and refresh checks; save local outputs; report median and spread; verify row counts/checksums; state exactly which analytical copy is refreshed and how staleness is detected.

### Module 6b — Polyglot Persistence and the Decision

**Available:** SQLite JSON benchmark script; expression-index explanation; key-value comparison script; ACID/BASE/CAP notes; local SQLite concurrency fallback; lab worksheet; and workload decision record.

**Important distinction:** the saved JSON and key-value output files are labelled as reference runs from a separate environment. They are useful to show expected output shape, but they are not the author's local benchmark evidence.

**Still required:** rerun JSON and key-value experiments locally; record the actual server/concurrency observation or explicitly document the fallback used; complete the real pod defence and project ticket; update the decision record with current evidence; remove any reference timings that cannot be reproduced.

### Module 7 — Final Project

The final-project material is kept in the separate [WeatherSense / Dummy_Databases-Project repository](https://github.com/aditichamoli1975/Dummy_Databases-Project), rather than duplicating it in this technical portfolio.

The official brief asks for a named stakeholder story, a documented schema with an enforced relationship, reproducible real-world data ingestion, an index with plan and before/after timing, parameterized external inputs and an injection demonstration, a constraint plus trigger or generated column, evaluation evidence, and a reachable interface. It also asks for a team charter, roles/contributions, dated plan, report and demo preparation.

**Still required:** compare the separate project against all seven criteria; run it from a clean environment; complete the dated plan and team/contribution record; capture current index/plan/timing and integrity/security evidence; prepare the live demo and individual explanation. A small sample dataset and a prepared runner do not by themselves prove the full criteria.

## Reflection logbook

Drafts are present for ref01, ref02, ref03, ref04, ref05, ref06a, ref06b and ref07. They are written from the technical artefacts currently available. The author must complete the sections about real peer/instructor interaction, help given or received, actual AI use, and personal learning. If an event did not happen, record that honestly rather than inventing it.

## Reproducibility and repository hygiene

- Python is pinned to 3.14 in .python-version.
- Dependencies are declared in pyproject.toml.
- GitHub Actions now generates a uv.lock artifact on pushes to main. Download the uv-lockfile artifact from the latest successful run or generate it with uv sync locally; review and commit uv.lock to the repository.
- .gitignore excludes virtual environments, databases, Parquet files and secrets.
- Do not commit generated .db, .sqlite, .duckdb, .parquet files, credentials, or personal data.
- Keep scripts and reproducible text evidence; record local versions and measurement conditions.

## Repository access

This repository remains private. The syllabus requires it to be public or readable by the instructor. I have not changed visibility. If it stays private, add the instructor as a collaborator using the address provided in the course LMS.

## Completion rule

A file in GitHub proves that an artefact exists; it does not prove that the author executed it or took part in a class activity. The final review should distinguish **implemented**, **locally run**, **captured as evidence**, and **personally reflected on**. Do not mark a task complete until the relevant kind of evidence exists.


## Automated evidence added to CI

The portfolio workflow now attempts a clean, sequential run of the reproducible technical exercises for Modules 1–6b on GitHub Actions using Python 3.14 and the dependencies resolved by `uv sync`. It saves command output as the `portfolio-module-run-evidence` workflow artifact (30-day retention) and publishes `uv.lock` separately.

The run logs cover:
- Module 1 smoke checks and telemetry-audit regression tests.
- Module 2 legacy fixture rebuild, SQL audits and contract tests.
- Module 3 dataset setup, query/index benchmarks and injection demonstration.
- Module 4 clean setup, two ingestion passes, trigger tests, read-only check and update test.
- Module 5 complete pipeline.
- Module 6a SQLite/DuckDB comparison, plans, boundary/compression tests and two refresh checks.
- Module 6b JSON, key-value and local SQLite concurrency-fallback exercises.

**Interpretation:** a successful CI run is reproducibility evidence for the checked-in code in the GitHub-hosted Linux environment. It is not proof that I ran the exercises on my own computer, attended a pod discussion, used an LLM in a particular way, or observed the course PostgreSQL server. Do not copy CI timings into a claim about local-machine performance. For final submission, download the run artifact, compare the outputs with the expected behaviour, and separately record local environment details where the assignment requires them.

The workflow does not claim to complete Module 7. WeatherSense remains in its separate repository and still needs its own clean-run demonstration, project/team evidence, and presentation preparation. Personal reflection and classroom interaction evidence also remains the author's responsibility.
