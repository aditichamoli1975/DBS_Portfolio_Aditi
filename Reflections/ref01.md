# Reflection 1 — Local-First Foundations

> **Personal draft for Aditi to review.** This draft reflects on the concepts and files in this portfolio. It does not claim that I completed SQL Island, collected campus data, used an AI assistant, or ran the local benchmarks. I will add those details only after I have done the work.

## What I take from this module

The most important distinction for me is that a database does not always need a separate server. SQLite can be embedded in an application and stored as a local file, which makes it a practical choice for a single-user or small local workflow. A client/server database becomes more useful when several clients need shared access, centralized permissions or concurrent writes. The choice should follow the workload rather than the idea that one technology is always more advanced.

I also need to separate three questions when I work with SQL: does the query run, does it return the right answer, and does it run efficiently enough? A successful query alone proves only the first of those.

## How the portfolio example supports the learning goal

The Module 1 example uses generated campus environmental readings to practise the path from data creation to ingestion and analysis. The data generator is deterministic and synthetic. It is suitable for testing repeatable queries, but it is not evidence about the air quality or comfort of a real campus.

The rolling-average query introduces a window function. Its result should be checked against the timestamp order and a small hand-calculated subset. EXPLAIN QUERY PLAN then helps explain the access path. SCAN and SEARCH are descriptions of how SQLite accesses data; neither one, by itself, proves that a query is correct or fast.

## What I still need to demonstrate

I need to run the environment check and scripts from a clean checkout, record the actual database row count and file size, and capture the SQLite shell and query-plan output. I also need to complete SQL Island and record the level I genuinely reached. The story seed needs a stakeholder and a decision that are meaningful to me; a fictional persona must be labelled as fictional.

## Personal evidence to add

- SQL Island level reached and one query that took effort: [complete after playing]
- Actual shell / query-plan observation: [paste local output and explain it]
- The real reason I chose or care about this data story: [write in my own words]
- Any AI prompt used and how I independently checked its SQL: [record only if it happened]
- Peer or instructor feedback: [record only if it happened]

## Next step

Use the run instructions in [Module 1](../Module01/README.md), then update the [telemetry run record](../Module01/telemetry-run-record.md) with local measurements.

## What I can improve next

I can make the evidence chain more precise by recording the exact command, environment, row count and database size from a clean run. I should explain one query-plan choice in relation to the actual query rather than treating the words SCAN or SEARCH as a performance verdict. I can also strengthen the story by identifying a real decision-maker and explaining what decision a reading or rolling average would support. SQL Island progress and any AI-assisted work should be added only after I have actually completed and checked them.

*Suggested critical-review prompt:* [Module 1 prompt in the AI prompt bank](../docs/AI_PROMPT_BANK.md#module-1--local-first-and-query-correctness).
