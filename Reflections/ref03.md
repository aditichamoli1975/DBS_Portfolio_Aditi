# Reflection 3 — LLM-Assisted SQL and Query Profiling

> **Personal draft for Aditi to review.** The saved query output in this repository is existing project evidence, not a claim that I personally ran it on my computer. I will replace or confirm it after reproducing the run locally.

## What I take from this module

An index is not automatically useful just because it exists. Its value depends on the query's filters, joins, ordering, selectivity and the query planner's chosen access path. A table scan can be reasonable when a query needs a large share of the rows; an index can be valuable for a selective lookup. The plan needs to be interpreted in the context of the question.

The dashboard task combines joins, aggregation, distinct counting and date filtering. It is especially important to check whether joins multiply rows before trusting a revenue total or customer count. For an AI-generated query, I should keep the original suggestion, test it against the schema and data, and explain any changes rather than treating fluent SQL as proof of correctness.

## What the current files show

The saved Module 3 output lists four cities, 500 distinct customers in each, and a revenue ranking. Its recorded plan includes a scan of the order-line table, primary-key lookups for related tables, and temporary B-trees for grouping, distinct counting and sorting. These are useful observations to reproduce and explain.

The revised benchmark script resets candidate indexes between configurations, so each timing corresponds to one isolated index choice. A separate single-day lookup measures the date index with repeated batches. I still need to run both scripts locally before drawing a conclusion from their timings.

## What I still need to demonstrate

I need to rebuild the warehouse, rerun the dashboard query and inspect its plan. I should run the benchmarks at least three times per configuration and report the median, with the configuration and environment stated. I also need to execute the SQL-injection demonstration and retain its output.

## Personal evidence to add

- Exact AI prompt and generated SQL, if I used an assistant: [paste]
- Independent correctness check and any change I made: [describe]
- Actual benchmark output, run count and median: [paste]
- What the query plan taught me about this particular workload: [write after inspection]
- Peer or instructor feedback: [record only if it happened]

## Next step

Use [Module 3](../Module03/README.md) to rebuild the dataset, rerun the dashboard and benchmarks, and complete the [LLM review record](../Module03/llm-review.md).

## What I can improve next

I can improve the quality of the query review by writing down the expected output grain before looking at the result, checking join cardinalities before aggregation, and testing date boundaries and NULL cases. For performance claims, I should preserve individual timings, report the median and explain each isolated index configuration so that I do not attribute an effect to the wrong index. I should also compare the safe parameterized query with the vulnerable construction and explain why values can be bound but SQL identifiers need an allow-list.

*Suggested critical-review prompt:* [Module 3 prompt in the AI prompt bank](../docs/AI_PROMPT_BANK.md#module-3--sql-review-query-plans-and-injection).
