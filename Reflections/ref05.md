# Reflection 5 — Normalization and Denormalization

> **Personal draft for Aditi to review.** The numbers in the existing result files are historical repository outputs. They are not represented here as measurements from my own current computer; I need to rerun the experiment and update the evidence.

## What I take from this module

Normalization is about representing each fact in the right place so that updates do not leave contradictory copies. Functional dependencies help explain why a particular key determines other attributes and why a flat relation can produce update, insertion and deletion anomalies.

Denormalization is a deliberate trade-off. A reporting table can reduce joins for a read-heavy query, but duplicated values must be refreshed and kept consistent. The design decision should consider reads, writes, update frequency, storage and the consequences of stale reports.

## What the current experiment is designed to show

The Module 5 workload creates a 200,000-row job-part relation, decomposes it into Machine, Part, Job and JobPart, and builds a denormalized reporting projection. The existing SQLite result file records a normalized query average of 121.876 ms and a denormalized query average of 88.979 ms. A separate output contains write timings, while the storage script attempts to measure database and table sizes.

Those numbers are useful as a starting point for analysis, but the revised benchmark should report medians, check that the two query designs return equivalent results and record the machine/software environment. Single-run write timings should be treated as indicative, not conclusive.

## My design position

For this workload, the defensible starting design is to keep the normalized tables as the operational source of truth and use a denormalized projection for the dashboard if local measurements justify it. The reporting table should have a defined refresh strategy and a way to identify when it was last refreshed. This avoids making duplicated reporting data the only authoritative copy.

## What I still need to demonstrate

I need to rebuild the dataset from scratch, verify the functional dependencies and keys, run the validation checks, repeat the read and write benchmarks, and capture storage output. If the new results differ, I should update the recommendation rather than forcing the data to support the existing conclusion.

## Personal evidence to add

- Actual median query timings and run count: [paste]
- Result-equivalence check: [paste]
- Database/table storage output and any measurement limitations: [paste]
- One anomaly and the business consequence it would cause: [explain]
- Actual peer or AI discussion, if it happened: [record]

## Next step

Run the Module 5 pipeline with uv run python Module05/run_lab.py, inspect each generated result file, and revise the [recommendation memo](../Module05/recommendation-memo.md) to match the results.

## What I can improve next

I can make the normalization argument more rigorous by stating the functional dependencies and candidate keys explicitly, then showing which anomalies the decomposition removes. Before comparing speed, I should verify that both query versions return exactly the same result. I can improve the benchmark by recording repeated measurements, medians, storage and write costs under a stated environment. Finally, the recommendation should include the operational cost of refreshing the denormalized projection and the risk of stale data—not just the fastest read time.

*Suggested critical-review prompt:* [Module 5 prompt in the AI prompt bank](../docs/AI_PROMPT_BANK.md#module-5--normalization-and-benchmark-method).
