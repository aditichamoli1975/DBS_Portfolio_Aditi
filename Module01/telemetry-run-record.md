# Module 1 — Telemetry Run Record

Run the generator from the repository root:

    uv run python Module01/telemetry_gen.py

The generator creates a deterministic synthetic campus dataset and a local SQLite database. The database is ignored by Git.

Record the values printed by your own run:

| Item | Actual result |
|---|---|
| Date and time of run | [fill in] |
| Python version | [fill in] |
| SQLite version | [fill in] |
| Rows inserted | [fill in] |
| Number of buildings | [fill in] |
| Number of sensors | [fill in] |
| Database file size | [fill in] |
| Generation + insert + index time | [fill in] |

## Query-plan evidence

Run the query in [rolling_average.sql](rolling_average.sql) against the generated database and paste the actual EXPLAIN QUERY PLAN output below.

    [Paste output from your local SQLite version]

## Interpretation

[Explain whether SQLite used the composite sensor/timestamp index, whether a temporary sort was needed, and why. Do not infer this from another machine's output.]
