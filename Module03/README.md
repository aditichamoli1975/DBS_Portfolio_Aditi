# Module 3 — LLM-Assisted SQL and Query Profiling

This module uses a synthetic sales warehouse to practise complex DQL, query-plan reading, index benchmarking and SQL injection prevention. The dataset is generated locally by a reproducible SQL setup script; the database file is not committed.

## Learning goals

1. Write multi-table queries with joins, grouping, aggregation and date filters.
2. Read SQLite EXPLAIN QUERY PLAN and distinguish scans from indexed searches.
3. Benchmark index effects using repeated runs and explain when an index is not useful.
4. Verify an LLM-generated query for correctness, performance and edge cases.
5. Prevent SQL injection by binding values rather than building SQL strings.

## Rebuild the dataset

From the repository root:

~~~powershell
uv run python Module03/setup_db.py
~~~

This runs setup.sql and reports the row counts. The expected fixture size is 2,000 customers, 500 products, 60,000 orders and 240,000 order lines.

## Task 1 — Dashboard query

The query calculates distinct customers and revenue by city for orders in 2025.

- [Dashboard SQL](task1_dashboard.sql)
- [Recorded query result and plan](task1_results.txt)
- [LLM verification worksheet](llm-review.md)

The saved result has four cities. The plan reports a scan of order_line, primary-key lookups for the joined tables, and temporary B-trees for grouping, distinct counting and sorting. Rebuild and rerun before treating this saved output as current evidence.

## Task 2 — Index benchmark

Run:

~~~powershell
uv run python Module03/bench.py
uv run python Module03/single_day_benchmark.py
~~~

The main benchmark uses three timed runs per configuration and reports the median. It resets the candidate indexes before each configuration, so the date, order-line and product indexes are tested separately rather than cumulatively. The single-day lookup uses repeated batches to make a short query measurable; its before/after plans show whether the date index is selected.

See [task2_results.txt](task2_results.txt) for the recorded results. Rerun locally and retain the output from your current machine.

## Task 3 — SQL injection

Run:

~~~powershell
uv run python Module03/injection_demo.py
~~~

The vulnerable function builds SQL with string interpolation; the safe function uses a bound parameter. [task3_results.txt](task3_results.txt) describes the expected behaviour of the course example. Run the script locally and replace or supplement the note with the actual output before claiming a completed test.

## Task 4 — Relational algebra

[task4_relational_algebra.md](task4_relational_algebra.md) translates the dashboard logic into relational-algebra operations and explains the relationship between selection, joins and aggregation.

## Reflection

See [Reflection 3](../Reflections/ref03.md). Complete [llm-review.md](llm-review.md) from the AI interaction and verification you actually performed.

## My query-review approach

The sales warehouse is a focused query-engineering exercise, not a claim that WeatherSense contains sales data. It isolates joins, aggregation, date boundaries and index behaviour. The central checks are whether the query returns the intended grain and whether the plan supports the access pattern.

For each query I check the result shape before discussing speed. In particular, I look for join multiplication, inclusive/exclusive date-boundary errors and whether a distinct count is needed. A saved benchmark is only a reference until I rerun it on my machine; the current local run, SQLite version, query plan and timing belong in the evidence worksheet.


## Query review checklist

Before accepting a dashboard query, check these points in order:

1. **Grain:** state what one output row represents (for example, one city and reporting period).
2. **Join cardinality:** check whether a one-to-many join multiplies revenue or customer rows before aggregation.
3. **Date interval:** prefer a half-open interval such as `created_at >= start` and `created_at < next_period` so adjacent periods do not overlap.
4. **Null behaviour:** decide whether missing dimension values should be excluded, grouped as unknown, or replaced for display.
5. **Plan:** read the EXPLAIN QUERY PLAN output for scans, indexed searches, temporary B-trees and join order. An index existing in the schema does not prove that the planner uses it.
6. **Security:** bind user-supplied values. Dynamic identifiers require an allow-list because SQL parameters cannot stand in for table or column names.

## Benchmark interpretation rules

The benchmark scripts are experiments, not universal database rankings. Keep the query, dataset, SQLite version, warm-up policy and cache conditions constant between configurations. Report the individual runs as well as the median where possible. The main benchmark resets the candidate indexes between configurations, so each reported result corresponds to one isolated index choice. The single-day lookup is a separate before/after experiment. For a useful comparison, verify result equality before interpreting elapsed time.


## Course source

The warehouse schema, dashboard question and injection exercise are based on the [official HSBI Databases Module 3 instructions](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/03-llm-assisted-sql-and-query-profiling.md). Files that reproduce course examples are labelled at source; benchmark interpretation and local evidence must come from this repository's own runs.
