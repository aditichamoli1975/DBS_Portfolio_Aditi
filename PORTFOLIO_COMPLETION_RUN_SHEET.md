# Portfolio Completion Run Sheet — Modules 1–6b

This is an additional submission checklist. It does not replace existing module instructions, results, or reflections. It records what still needs to be personally verified before presenting the portfolio.

**Status rule:** leave an item unchecked until the work has actually been completed and the evidence has been saved. GitHub Actions results are CI evidence; they are not a substitute for a local run or personal course activity.

## Before running the modules

- [ ] Confirm the repository is accessible to the instructor (public, or instructor added as a collaborator).
- [ ] From a clean checkout, record the operating system, Python version, and uv version.
- [ ] Run `uv sync` and confirm that dependency installation succeeds.
- [ ] Generate the lockfile with `uv lock` (or `uv sync` if it resolves the lockfile) and review `uv.lock` before committing it.
- [ ] Check `.gitignore` before staging any generated files. Do not commit virtual environments, database files, Parquet outputs, credentials, or private data.

## Module 1 — Local-first foundations

- [ ] Run the environment check and Module 1 scripts using the instructions in [Module01/README.md](Module01/README.md).
- [ ] Save the actual local telemetry row count, database file size, and relevant run timings in [the telemetry run record](Module01/telemetry-run-record.md).
- [ ] Capture a SQLite shell observation and explain one query-plan detail in my own words.
- [ ] Complete SQL Island and record only the level and query progress actually reached.
- [ ] Complete the stakeholder/story prompt with a genuine personal reason or clearly labelled fictional scenario.
- [ ] If I used an AI assistant, record the actual prompt and explain how I independently checked its SQL. If I did not use one, say so.

## Module 2 — Data contracts and legacy schema audits

- [ ] Rebuild the legacy fixture and rerun the cardinality and defect queries.
- [ ] Run the contract implementation and tests; save the actual output.
- [ ] Explain the practical consequence of at least one identified data defect.
- [ ] Complete the study log with two ER/EER examples I actually reviewed and the sources used.
- [ ] Add pod or instructor feedback only if the discussion occurred; otherwise state that it did not occur.

## Module 3 — LLM-assisted SQL and query profiling

- [ ] Rebuild the dataset and rerun the dashboard query and query-plan inspection.
- [ ] Rerun the benchmark with repeated measurements; record the run count, individual timings, median, and environment.
- [ ] Explain the observed plan operators and compare each isolated index configuration with the baseline.
- [ ] Run the SQL-injection demonstration and retain its actual output.
- [ ] Record real AI use and independent verification only if applicable.

## Module 4 — Integrity, constraints, ingestion, and triggers

- [ ] Rebuild the database from a clean state.
- [ ] Test the important constraints, including an invalid input that is rejected.
- [ ] Confirm foreign-key enforcement on the same connection used for the test.
- [ ] Run ingestion twice and record the before/after row counts.
- [ ] Inspect and record actual alarm and audit rows.
- [ ] Rerun the trigger-cost benchmark and record the environment and repeated timings.
- [ ] Verify the read-only example and describe its SQLite connection/file boundary accurately.

## Module 5 — Normalization versus denormalization

- [ ] Run the complete pipeline from [Module05/README.md](Module05/README.md).
- [ ] Confirm candidate keys and functional dependencies against the exercise relation.
- [ ] Verify that normalized and denormalized queries return equivalent results.
- [ ] Rerun read benchmarks and report repeated timings and medians.
- [ ] Repeat or clearly qualify write-cost measurements; record database/storage sizes where supported.
- [ ] Update the recommendation memo to match the fresh evidence, including refresh and consistency costs.

## Module 6a — DuckDB and Parquet analytics

- [ ] Run preparation and Parquet export.
- [ ] Verify source/export row counts and the documented aggregate checks; do not describe an aggregate sum as a checksum.
- [ ] Rerun the SQLite/DuckDB analytical comparison and report repeated timings, median, and spread.
- [ ] Inspect and explain the relevant DuckDB `EXPLAIN ANALYZE` operator.
- [ ] Rerun boundary and compression comparisons; record file sizes and codec.
- [ ] Run the refresh check twice and record the outputs.
- [ ] Update the decision memo and reflection using only verified results.

## Module 6b — Polyglot persistence and engine decision

- [ ] Rerun the JSON query benchmark and save both indexed and non-indexed query plans.
- [ ] Rerun the key-value comparison; record the backend, persistence behaviour, repeated timings, and median.
- [ ] Record the authorized shared-server/concurrency activity if it actually took place.
- [ ] If the shared-server activity was unavailable, state that clearly and identify the SQLite concurrency script as a local fallback—not as a server observation.
- [ ] Complete the real project ticket and pod defence notes, or explicitly state which activity did not take place.
- [ ] Update the decision record to separate requirements, measured evidence, limitations, and the final choice.

## Reflections and final review

- [ ] Review Reflections 01–06b and replace prompts only with my own truthful experience.
- [ ] State honestly what I implemented, what I ran locally, what evidence I captured, and what I personally reflected on.
- [ ] Do not invent AI prompts, SQL Island progress, peer discussions, instructor feedback, or measurements.
- [ ] Check that every result described as a current local measurement has a corresponding local run and saved output.
- [ ] Check all Markdown links and confirm the instructor can open the repository.

## Evidence record

Use this small record when capturing a local run. Keep secrets and private data out of the repository.

| Field | Record |
|---|---|
| Module / task | |
| Date and time | |
| Operating system | |
| Python version | |
| uv version | |
| Command(s) run | |
| Result / output file | |
| What I learned or verified | |
| Limitations / errors | |

## Scope note

This run sheet covers the technical portfolio Modules 1–6b. It does not claim that Module 7 / the separate final project is complete. If the professor's submission requires the final project as well, it must be assessed separately against the official project brief.
