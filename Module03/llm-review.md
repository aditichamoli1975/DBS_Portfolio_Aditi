# Module 3 — LLM-Assisted SQL Review

This is the record for the actual AI-assisted query task. Complete it only after using an assistant and checking the output locally.

## Question to answer

For each city, calculate the number of distinct customers and total revenue from orders placed in 2025. Sort the cities by revenue, highest first.

## Prompt actually used

[Paste the exact prompt you sent, including the schema or relevant table definitions.]

## Generated SQL

[Paste the first generated query. Keep the original suggestion so the verification process is visible.]

## Independent correctness checks

- [ ] The query returns one row per city.
- [ ] The date filter includes 2025-01-01 and excludes 2026-01-01.
- [ ] The joins do not multiply customer counts or revenue.
- [ ] COUNT(DISTINCT customer_id) is used for distinct customers.
- [ ] Revenue is computed from quantity multiplied by product price.
- [ ] The result is sorted by total revenue descending.
- [ ] The output matches the independently checked result in task1_results.txt after rebuilding the same dataset.

## Plan and performance

Run the query with EXPLAIN QUERY PLAN. Paste the actual output and explain the SCAN, SEARCH and temporary B-tree operations.

[Paste your plan and interpretation.]

## What the model got right / wrong

- Correct part: [your observation]
- Incorrect or incomplete part: [your observation]
- Change made: [your change]
- How I verified the final query: [actual test and output]

If no AI assistant was used for this task, state that instead of inventing a prompt or generated query.
