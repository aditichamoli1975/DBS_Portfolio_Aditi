# Module 1 — Local-First Foundations

This module establishes the working environment for the portfolio and introduces SQLite as an embedded database. I use a small campus-monitoring example to practise the workflow from data generation to SQL queries and query-plan inspection. The campus readings are synthetic learning data, not measurements collected from a real university.

## Learning goals

1. Explain the course's challenge-/project-based approach and portfolio assessment.
2. Maintain a personal GitHub portfolio with a useful commit history and a safe .gitignore.
3. Reproduce the Python/database toolchain with uv and Python 3.14, then generate and commit the resolved uv.lock file.
4. Explain the difference between embedded and client/server databases using a workload-based argument.
5. Create and inspect a SQLite database and query it from Python using bound parameters.
6. Ask an LLM to draft a query, then verify its result and execution plan independently.

## My practical work

| Area | Artefact | What it demonstrates |
|---|---|---|
| Repository and Git | [Root README](../README.md), [.gitignore](../.gitignore) | Personal portfolio structure and exclusion of local databases/secrets |
| Environment | [.python-version](../.python-version), [pyproject.toml](../pyproject.toml), [uv-check.py](../uv-check.py) | Python pin, dependency definition and environment verification |
| First SQLite database | [first_database.py](first_database.py) | Table creation, inserts and parameterized reads |
| Telemetry generation | [telemetry_gen.py](telemetry_gen.py) | Deterministic generation of 50,000 campus sensor readings |
| CSV ingestion example | [load_sensor_data.py](load_sensor_data.py), [sample CSV](sensor_readings.csv) | CSV parsing and parameterized batch insertion |
| SQLite shell | [Shell tour](sqlite-shell-tour.md) | Dot-commands, schema inspection, query timing and dump |
| SQL practice | [SQL Island record](sql-island.md) | Interactive SQL exercise notes; complete the personal progress fields after playing |
| Parameterized query | [query_telemetry.py](query_telemetry.py) | Bound parameters for sensor, metric, time, threshold and row limit |
| Telemetry quality audit | [quality_audit.py](quality_audit.py) | Checks required fields, metric/unit consistency, domain ranges and duplicate sensor/timestamp groups |
| Query plan | [Rolling average SQL](rolling_average.sql) | Window function and EXPLAIN QUERY PLAN |
| Story | [Story seed](story-seed.md) | Candidate domain and the personal details still to be completed |
| AI verification | [Verification record](llm-verification.md) | Record an actual prompt, generated SQL and independent checks |
| Run evidence | [Telemetry run record](telemetry-run-record.md) | Capture the local row count, database size, timing and plan |

## Run the module

Run these commands from the repository root in the VS Code terminal.

~~~powershell
uv sync
uv run python uv-check.py
uv run python Module01/first_database.py
uv run python Module01/telemetry_gen.py
uv run python Module01/query_telemetry.py BLD_A_R101_TEMP
uv run python Module01/quality_audit.py
uv run python tests/smoke_module01.py
~~~

The telemetry generator creates a local SQLite database. It is intentionally excluded from Git; the script is the reproducible source. Record the values from your own run in [telemetry-run-record.md](telemetry-run-record.md).

To inspect the generated database with the SQLite command-line shell:

~~~powershell
sqlite3 Module01/campus_telemetry.db
~~~

Then use the commands in [sqlite-shell-tour.md](sqlite-shell-tour.md). The separate SQLite shell executable may need to be installed on Windows; Python's built-in sqlite3 module is already available through the standard library.

## What counts as evidence

A source file proves that an implementation is present; it does not prove that I ran it. Before submission I need to retain actual terminal output or screenshots for the environment check, shell tour, telemetry row count/file size, and query plan. SQL Island progress and the story seed must describe my own work. AI verification must record an interaction that actually happened.

## Reflection

See [Reflection 1](../Reflections/ref01.md).

## Portfolio context and design choices

I use a campus-building telemetry example as the running context for the first database exercises. It is intentionally a small, synthetic dataset: it lets me practise ingestion, parameterized reads and query plans without implying that I collected readings from a real building. The same local-first perspective is relevant to WeatherSense, but the two repositories remain separate.

The main design question in this module is: **what is the smallest reliable path from a raw reading to a query I can explain?** The scripts separate generation, ingestion and querying so that each stage can be inspected independently. For a submission, I will attach output from my own clean run rather than treating committed sample output as proof of execution.
