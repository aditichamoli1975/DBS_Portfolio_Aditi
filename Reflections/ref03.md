# Reflection 3 — LLM-Assisted SQL and Query Profiling

## Take-away

I learned not to treat an index as an automatic performance improvement. The useful question is whether the index matches the query's filtering and join pattern, and whether the planner actually uses it. The query plan and repeated timing results need to be considered together.

## What went well

The dashboard exercise joins customer, order, order-line and product data to calculate customer counts and revenue by city. The saved results show four cities with 500 distinct customers each. The benchmark records three runs per configuration and reports the median. A separate single-day lookup improved from a median of 3.710 ms to 0.357 ms after adding an index on the order date.

## What was difficult

The cumulative benchmark was harder to interpret than a simple before/after test. Adding indexes one after another changes the configuration each time, so the result for a later index is affected by the earlier indexes too. I need to describe that limitation rather than attributing every timing change to one index in isolation.

## Exploration and open questions

The dashboard query still needed a scan of the order-line table and temporary B-trees for grouping, distinct counting and sorting. The single-day lookup was more selective and benefited from the date index. This comparison helped me understand why the same index can be useful for one query and irrelevant to another.

## Interaction with peers and instructors

[Add the real peer review or instructor feedback from this module. If no discussion occurred, say so.]

## How I verified AI suggestions

[Record the exact query prompt and the SQL the assistant suggested, if you used one. Explain how you checked the result rows, the query plan and edge cases. If no AI was used, state that.]

## Help and extra work

[Record actual help given or received.]

## Evidence and next step

See [Module 3](../Module03/README.md), including the dashboard query, plan output, benchmark and injection demonstration. I should rerun the benchmarks locally and keep the output tied to the current script version before submission.
