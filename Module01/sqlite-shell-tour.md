# SQLite Shell Tour — Module 01

This exercise introduces the SQLite command-line interface using the campus telemetry database.

## 1. Check whether the shell is installed

In PowerShell:

```powershell
sqlite3 --version
```

If PowerShell reports that the command is not recognised, install the SQLite command-line tools for your operating system or use Python's `sqlite3` module as an alternative. Python's SQLite module does not automatically provide the separate `sqlite3` shell executable.

## 2. Generate the exercise database

From the repository root:

```powershell
uv run python Module01/telemetry_gen.py
```

## 3. Open the database

```powershell
sqlite3 Module01/campus_telemetry.db
```

Inside the SQLite shell:

| Command | Purpose |
|---|---|
| `.help` | List shell commands |
| `.databases` | Show attached databases |
| `.tables` | List tables |
| `.schema sensor_readings` | Display the table definition |
| `.headers on` | Show column names |
| `.mode column` | Align query output in columns |
| `.timer on` | Display elapsed query time |
| `.quit` | Exit the shell |

## 4. Practise SQL

```sql
SELECT COUNT(*) AS total_readings
FROM sensor_readings;

SELECT DISTINCT building
FROM sensor_readings
ORDER BY building;

SELECT metric, COUNT(*) AS readings,
       ROUND(AVG(value), 2) AS average_value
FROM sensor_readings
GROUP BY metric
ORDER BY metric;

SELECT sensor_id, recorded_at, value, unit
FROM sensor_readings
WHERE metric = 'temperature' AND value > 25
ORDER BY value DESC
LIMIT 10;

EXPLAIN QUERY PLAN
SELECT recorded_at, value
FROM sensor_readings
WHERE sensor_id = 'BLD_A_R101_TEMP'
  AND recorded_at >= '2026-01-01 00:00:00'
ORDER BY recorded_at;
```

## 5. Interpret the plan

Record whether the final query uses `idx_readings_sensor_time`. Explain which part of the index matches the equality filter and which part matches the timestamp range/order. Base your explanation on the plan printed by your SQLite version.

## Evidence to retain

Record your SQLite version, the row count, one aggregate query result, and the query-plan output. Use your own terminal output; results can differ slightly across SQLite versions and machines.
