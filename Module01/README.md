# Module 01 — Local-First & Toolchain Setup

Setting up a reproducible local environment for database engineering using Python 3.14, `uv`, SQLite, and VS Code, along with baseline performance measurement and query execution plan analysis.

## Pod Members

- **Rithwik** — [@RxckysomA](https://github.com/RxckysomA) ·[Portfolio](https://github.com/RxckysomA/dbs-portfolio)
- **Sevim** — [@sevim26](https://github.com/sevim26) · [Portfolio](https://github.com/aditichamoli1975/DBS_Portfolio_Aditi)
- **Aditi** — [@aditichamoli1975](https://github.com/aditichamoli1975) · [Portfolio](https://github.com/aditichamoli1975/dbs-portfolio)

## Learning Goals

<a id="lg1"></a>

### LG1 — `toolchain`

Set up a reproducible local development environment using Python 3.14, `uv`, SQLite, and Git/VS Code. Pin the Python version and use a lockfile to make the environment reproducible.

**Evidence:** [Task 3 — Environment Setup](#task-3-environment-setup)

<a id="lg2"></a>

### LG2 — `shell`

Use the `sqlite3` command-line shell to create databases, inspect schemas, execute SQL scripts, and measure query execution time.

**Evidence:** [Task 4 — SQLite Shell Tour](#task-4-sqlite-shell-tour)

<a id="lg3"></a>

### LG3 — `sql-basics`

Demonstrate relational query skills, filtering, aggregation, and interactive problem-solving through SQL exercises.

**Evidence:** [Task 5 — SQL Island](#task-5-sql-island)

<a id="lg4"></a>

### LG4 — `performance`

Generate synthetic telemetry data, load it into SQLite efficiently, measure query performance, and investigate execution plans using `EXPLAIN QUERY PLAN`.

**Evidence:** [Task 6 — Telemetry Generator](#task-6-telemetry-generator), [Task 7 — LLM Query Plan Verification](#task-7-llm-query-plan-verification)

---

<a id="task-1-2"></a>

## Task 1 & 2 — Repository Setup & Pod Coordination

**Proves:** [LG1](#lg1)

- Personalized the root `README.md` and added the instructor as a GitHub collaborator.
- Configured `.gitignore` to exclude `.venv/`, `*.db`, `*.db-journal`, `*.duckdb`, `*.parquet`, and `__pycache__/`.
- Established pod roles, with Rithwik as the lead for Module 1.
- Organized the repository to keep source code and documentation version-controlled while excluding generated database files.

**Repository:** [Sevim's Database Portfolio](https://github.com/sevim26/dbs-portfolio)

<a id="task-3-environment-setup"></a>

## Task 3 — Environment Setup

**Proves:** [LG1](#lg1)

The objective was to create a reproducible development environment with a pinned Python version and a deterministic dependency lockfile.

### Setup commands

```powershell
uv python install 3.14
uv init
uv python pin 3.14
uv sync
uv run uv-check.py
```

### What each command does

- `uv python install 3.14` downloads the selected Python version.
- `uv init` initializes the project configuration, if one does not already exist.
- `uv python pin 3.14` records the Python version in `.python-version`.
- `uv sync` synchronizes the project environment and generates or updates `uv.lock`.
- `uv run uv-check.py` runs the environment verification script.

### Project files

- `.python-version` — specifies the Python version used by the project.
- `pyproject.toml` — stores project metadata and dependency configuration.
- `uv.lock` — locks dependency versions for reproducible installations.

**Why this matters:** a reproducible environment reduces differences between machines and makes the project easier to install, test, and maintain.

<a id="task-4-sqlite-shell-tour"></a>

## Task 4 — Meet the `sqlite3` Shell

**Proves:** [LG2](#lg2)

The SQLite command-line interface provides a direct way to create databases, inspect table structures, execute SQL, and measure query execution time without requiring a separate database server.

### Open a database

```sql
sqlite3 telemetry.db
```

This opens `telemetry.db`, creating the database file if it does not already exist.

### Useful SQLite dot-commands

These commands are entered inside the SQLite shell. They are shell commands rather than ordinary SQL statements.

| Command | Purpose |
|---|---|
| `.help` | Lists available SQLite shell commands |
| `.tables` | Lists tables in the current database |
| `.schema sensor_data` | Displays the SQL definition of a table |
| `.mode column` | Formats results into aligned columns |
| `.headers on` | Displays column names in query output |
| `.timer on` | Displays query execution timing |
| `.read schema.sql` | Executes SQL statements from a file |
| `.quit` | Exits the SQLite shell |

### Example shell session

```sql
.help
.tables
.schema sensor_readings
.mode column
.headers on
.timer on
.read schema.sql
.quit
```

The `.schema` command is especially useful when working with an unfamiliar database because it reveals the table definitions, column types, and constraints.

The `.timer on` command provides a simple baseline for comparing query execution times before and after changes to a query or index.

**Key takeaway:** the SQLite shell is a lightweight but powerful database inspection and debugging tool.

<a id="task-5-sql-island"></a>

## Task 5 — SQL Island

**Proves:** [LG3](#lg3)

SQL Island is an interactive SQL learning environment that presents database exercises as a small adventure.

**Exercise:** [Play SQL Island](https://sql-island.informatik.uni-kl.de/)

The goal is to practice SQL statements interactively and improve understanding of relational query mechanics.

Topics to practice include:

- `SELECT` — retrieving data.
- `WHERE` — filtering rows.
- `ORDER BY` — sorting results.
- `GROUP BY` — aggregating data by category.
- Aggregate functions such as `COUNT()`, `AVG()`, `MIN()`, and `MAX()`.
- Combining filtering and aggregation to answer practical questions.

**Evidence:** record the completed exercises and answers in `sql-island.md`.

<a id="task-6-telemetry-generator"></a>

## Task 6 — Generate and Load Synthetic Telemetry

**Proves:** [LG4](#lg4)

### Scenario

A machine shop wants to monitor temperature and humidity across multiple devices. Instead of collecting sensor data manually, a Python script generates synthetic readings and inserts them into a local SQLite database.

This creates a repeatable dataset for practicing data ingestion, SQL queries, and performance measurement.

### Database schema

The following table stores the synthetic sensor readings.

```sql
CREATE TABLE IF NOT EXISTS sensor_readings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    device_id TEXT NOT NULL,
    temperature REAL NOT NULL,
    humidity REAL NOT NULL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
);
```


### Run the generator

```powershell
uv run python telemetry_gen.py
```

### Verify the inserted data

Open the database:

```powershell
sqlite3 telemetry.db
```

Then execute:

```sql
.headers on
.mode column

SELECT COUNT(*) AS total_readings
FROM sensor_readings;

SELECT
    device_id,
    COUNT(*) AS reading_count,
    ROUND(AVG(temperature), 2) AS avg_temperature,
    ROUND(AVG(humidity), 2) AS avg_humidity
FROM sensor_readings
GROUP BY device_id
ORDER BY device_id;
```

The first query should return 50,000 rows in total after one successful run against a fresh database.

The second query summarizes readings for each device. Since the device assignment is random, the number of readings per device is not guaranteed to be identical.

### Files and evidence

- `telemetry_gen.py` — generates and inserts synthetic data.
- `telemetry.db` — generated SQLite database; normally excluded from Git.
- SQL query output — should be captured after running the queries.
- Execution timings — should be measured and recorded rather than estimated.

### Embedded database observation

The complete dataset is stored in a local SQLite file. No separate database server is required.

This makes SQLite suitable for local analysis, prototypes, and small-to-medium datasets that do not require a centralized database service.

**Performance evidence to record:**

| Measurement | Result |
|---|---|
| Number of generated rows | 50,000 per run |
| Number of devices | 10 |
| Database file size | Measure after insertion |
| Data generation and insertion time | Measure during execution |
| Aggregation query time | Measure with `.timer on` |

The file size and execution times should be filled in using actual command output from the local environment.

<a id="task-7-llm-query-plan-verification"></a>

## Task 7 — LLM-Assisted SQL Query Plan Verification

**Proves:** [LG4](#lg4)

### Objective

Use an LLM to help construct a SQL query, then independently verify the query's behavior and execution plan with SQLite.

The purpose is not simply to obtain a query that runs. It is to understand what the query does, whether the result is correct, and how SQLite executes it.

### Query: rolling average temperature

The following query calculates a rolling average of temperature for each device. It considers the current row and the four preceding rows, ordered by timestamp.

```sql
EXPLAIN QUERY PLAN
SELECT
    device_id,
    timestamp,
    temperature,
    AVG(temperature) OVER (
        PARTITION BY device_id
        ORDER BY timestamp
        ROWS BETWEEN 4 PRECEDING AND CURRENT ROW
    ) AS rolling_avg_temp
FROM sensor_readings
WHERE device_id = 'DEV_001';
```

### Understanding the query

- `WHERE device_id = 'DEV_001'` filters the readings to one device.
- `PARTITION BY device_id` defines the groups used by the window function.
- `ORDER BY timestamp` determines the sequence of rows for the rolling calculation.
- `ROWS BETWEEN 4 PRECEDING AND CURRENT ROW` defines a window containing up to five rows.
- `AVG(temperature)` calculates the mean temperature within that window.
- `EXPLAIN QUERY PLAN` asks SQLite to describe the planned execution strategy instead of returning the rolling-average results.

For the first four rows of a device's history, the window contains fewer than five rows. Starting with the fifth row, it can contain five rows.

### Execute the query and inspect its plan

To see the plan:

```sql
EXPLAIN QUERY PLAN
SELECT
    device_id,
    timestamp,
    temperature,
    AVG(temperature) OVER (
        PARTITION BY device_id
        ORDER BY timestamp
        ROWS BETWEEN 4 PRECEDING AND CURRENT ROW
    ) AS rolling_avg_temp
FROM sensor_readings
WHERE device_id = 'DEV_001';
```

To see the actual calculated values, remove `EXPLAIN QUERY PLAN`:

```sql
SELECT
    device_id,
    timestamp,
    temperature,
    AVG(temperature) OVER (
        PARTITION BY device_id
        ORDER BY timestamp
        ROWS BETWEEN 4 PRECEDING AND CURRENT ROW
    ) AS rolling_avg_temp
FROM sensor_readings
WHERE device_id = 'DEV_001'
ORDER BY timestamp;
```

### What to look for in the execution plan

SQLite may report operations such as:

- `SCAN sensor_readings` — scans table rows.
- `SEARCH sensor_readings USING ...` — searches using an available access path, such as an index.
- `USE TEMP B-TREE FOR ORDER BY` — indicates that a temporary B-tree is used to satisfy an ordering requirement.

The exact output depends on the SQLite version, available indexes, and query plan chosen by the optimizer.

Because the original schema does not define an index on `device_id` or `timestamp`, SQLite may scan the table and perform additional sorting work.

## Reflection 1

[Reflection 1](../Reflections/ref01.md)
