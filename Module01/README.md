# Module 1 — Introduction & Local-First Foundations

**Official brief:** [Module 1 — Introduction & Local-First Foundations](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/01-introduction-and-local-first.md)

## Learning goals

1. Explain the course's challenge-/project-based approach, portfolio assessment, and the role of Task Pods.
2. Set up a personal GitHub portfolio with a clean commit history and a `.gitignore` that excludes databases and secrets.
3. Set up and verify the course toolchain with `uv`, Python 3.14, SQLite, and the supporting tools.
4. Use the `sqlite3` shell and basic SQL to inspect and query a local database.
5. Generate or load telemetry data, query it from Python/SQLite, and record reproducible evidence.
6. Use an LLM to draft SQL, then verify correctness and the query plan independently.

## Evidence map

| Professor's suggested evidence | Expected location | Current repository status |
|---|---|---|
| Personal repository, instructor collaborator, first commits | GitHub repository settings and commit history | Check in GitHub; not provable from a README |
| Clean `.gitignore` | [`.gitignore`](../.gitignore) | Present; verify it excludes database and secret files |
| Module learning goals and working interlinks | This README and [root README](../README.md) | Present |
| Story seed: person, decision, first query, data source | `story-seed.md` | To add in your own words |
| SQL Island answers and progress evidence | `sql-island.md`, screenshot | To add |
| Reproducible `uv` environment and verification | root `pyproject.toml`, `uv.lock`, `uv-check.py` | Not present in this repository yet |
| SQLite shell tour | `shell-tour.txt`, `tour.sql` | To add |
| Telemetry generator and loader | generator/loader scripts | Existing telemetry work should be checked and linked here; the course evidence set is not yet complete |
| Telemetry row count, database size, query outputs | text results or screenshot (not the database file) | To add actual local measurements |
| LLM prompt, generated SQL, `EXPLAIN QUERY PLAN`, verification note | query and result files | To add |
| Reflection | [`Reflections/ref01.md`](../Reflections/ref01.md) | Present; personalise and verify every statement |

## Important course rules

- The course uses a local-first approach: SQLite is an embedded database, not a server that must be deployed for every local application.
- Use the official module brief as the source for task details. Core tasks are the normal route to the learning goals, but the syllabus permits equivalent evidence when it demonstrates the same goals.
- Never commit generated `.db`, `.duckdb`, `.parquet`, or secret `.env` files. Commit scripts and reproducible text evidence instead.
- AI-generated SQL and explanations must be checked against actual query results and execution plans.

## Working files

Add the remaining evidence as you complete it. Do not fill result tables with estimated timings or claim tasks are complete before you have run and checked them.
