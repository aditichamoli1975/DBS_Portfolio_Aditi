# Reflection 3 – LLM-Assisted SQL & Query Profiling

## Take-away

We learned how to build complex SQL queries using JOINs, GROUP BY, COUNT(DISTINCT) and SUM. We also learned how to interpret SQLite query execution plans and understand the role of indexes in query performance.

Our most important takeaway was that adding an index does not automatically make every query faster. Its effectiveness depends on the query structure and how the database planner executes it.

## What Went Well?

We successfully created a SQLite database containing 2,000 customers, 500 products, 60,000 orders and 240,000 order lines.

We completed the dashboard query by joining four tables and calculating the number of distinct customers and total revenue for each city. We also successfully demonstrated SQL injection and prevented it using parameterized queries.

## What Was Difficult?

We initially found it challenging to interpret EXPLAIN QUERY PLAN results, especially the differences between SCAN and SEARCH operations.

Understanding why SQLite sometimes ignored an available index was also difficult. The benchmark results were surprising because some index configurations made our dashboard query significantly slower.

## What Did We Explore Further?

We compared query execution times with different index configurations.

For the dashboard query, the baseline median was 185.32 ms. Adding indexes did not improve its performance in our experiment.

However, the single-day lookup improved from 3.710 ms to 0.357 ms after adding an index on orders(ordered_on).

We also tested SQL injection with the payload `' OR '1'='1` and compared vulnerable string concatenation with safe parameterized queries.

## Collaboration and Feedback

We used the module instructions and practical examples to guide our work. We also used AI assistance to understand SQL concepts, review query structures and interpret execution plans.

## AI Usage and Verification

We used AI assistance to understand SQL joins, relational algebra, indexing and SQL injection.

We verified the generated SQL by executing it against our local SQLite database. We checked the actual query results, execution plans and benchmark timings rather than relying only on AI-generated explanations.

We also tested both vulnerable and parameterized queries to verify the SQL injection demonstration.

## What Do We Need Help With?

We would like to understand composite indexes, query planner decisions and optimization techniques for complex analytical queries on larger databases.

We would also like to explore window functions and compare them with correlated subqueries.
