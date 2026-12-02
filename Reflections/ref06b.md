# Reflection 6b — Polyglot Persistence and the Engine Decision

> **Personal draft for Aditi to review.** The existing key-value benchmark is marked as a separate-environment reference, and the PostgreSQL concurrency activity requires an authorized course environment. I will not claim either as completed until I have the corresponding evidence.

## What I take from this module

Polyglot persistence is useful when different parts of an application have genuinely different access patterns. It is not a reason to use several databases simply to demonstrate variety. Relational tables, JSON documents and key-value stores each make different operations natural, and each introduces different consistency, indexing and operational trade-offs.

The JSON expression-index exercise highlights a subtle point: an index on a particular expression is most useful when the query uses a matching expression. A logically similar expression may not use that index, so the query plan needs to be checked rather than assumed.

## How I approach the decision

For operational records and local point lookups, SQLite is a reasonable starting point. For large analytical scans over Parquet, DuckDB is a stronger fit. A key-value store may help a narrowly defined lookup, but the comparison should include persistence, durability, key design and update behavior—not just elapsed time.

The PostgreSQL concurrency exercise is a separate server-side concern. It cannot be inferred from local SQLite work or from having a runner script in the repository.

## What I still need to demonstrate

I need to rerun the JSON and key-value comparisons locally, record the backend used by the key-value library, and complete the authorized PostgreSQL activity if the course environment is available. I should then update the decision record to distinguish measured findings from design assumptions.

## Personal evidence to add

- JSON query plan for the indexed and non-indexed expressions: [paste]
- Key-value vs SQLite benchmark runs and median: [paste]
- Backend and persistence details: [paste]
- PostgreSQL concurrency output from the authorized course environment: [paste, if available]
- Actual neighbouring-pod discussion and AI verification: [record only if they happened]

## Next step

Use [Module 6b](../Module06b/README.md), complete the [lab notes](../Module06b/lab.md), and revise the [decision record](../Module06b/decision-record.md) from verified evidence.

## What I can improve next

I can make the polyglot decision more evidence-led by stating the access pattern and consistency needs before selecting an engine. For JSON, I should compare the exact indexed expression with a non-matching expression and preserve both query plans. For key-value storage, I should report the actual backend and persistence behaviour as well as timings. I should keep local SQLite concurrency evidence separate from observations on an authorized shared PostgreSQL server, and include the operational costs of backup, credentials, availability and recovery in the final decision.

*Suggested critical-review prompt:* [Module 6b prompt in the AI prompt bank](../docs/AI_PROMPT_BANK.md#module-6b--polyglot-persistence-and-engine-selection).
