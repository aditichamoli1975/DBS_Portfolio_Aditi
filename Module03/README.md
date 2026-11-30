
# Module 3 – LLM-Assisted SQL & Query Profiling

## Overview

This module focuses on advanced SQL queries, query
execution plans, index benchmarking and SQL security.

The practical work uses a SQLite database containing
customers, products, orders and order lines.

## Database Setup

The database was generated using:

- `setup.sql`
- SQLite
- Python 3.14

Database size:

| Table | Records |
|---|---:|
| customer | 2,000 |
| product | 500 |
| orders | 60,000 |
| order_line | 240,000 |

## Task 1 – LLM-Assisted SQL

**Objective:** Calculate the number of distinct
customers and total revenue for each city in 2025.

Files:
- [Dashboard SQL](task1_dashboard.sql)
- [Query Results and Execution Plan](task1_results.txt)

The query joins four tables, filters orders by date,
groups results by city and sorts by revenue.

## Task 2 – Index Benchmark

**Objective:** Investigate how indexes affect query
execution time and query plans.

Files:
- [Benchmark Script](bench.py)
- [Single-Day Benchmark](single_day_benchmark.py)
- [Benchmark Results](task2_results.txt)

The experiment showed that indexes do not
automatically improve every query.

The date index significantly improved the
single-day lookup, while the dashboard query
became slower under the tested configurations.

## Task 3 – SQL Injection

**Objective:** Demonstrate SQL injection and
understand the importance of parameterized queries.

Files:
- [Injection Demonstration](injection_demo.py)
- [Test Results](task3_results.txt)

The experiment compared vulnerable string-built
SQL queries with safe bound parameters.

## Task 4 – Relational Algebra

**Objective:** Translate the dashboard query into
relational algebra and compare it with SQL.

File:
- [Relational Algebra Expression](task4_relational_algebra.md)

The expression covers selection, joins and
aggregation.

## Reflection

See [Reflection 3](../Reflections/ref03.md).

## Conclusion

This module provided practical experience with
complex SQL queries, SQLite query plans, index
performance and SQL injection prevention.
