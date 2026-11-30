# Module 1 — First LLM-Assisted Query Verification

This file is a record sheet. Complete the run-specific fields after using an AI assistant and executing the SQL locally.

## Prompt

Ask for a query that calculates a five-reading rolling average for one sensor, ordered by timestamp. Include the table definition and explain the meaning of the window frame.

## Candidate SQL

See [rolling_average.sql](rolling_average.sql).

## Independent checks

- [ ] Confirm the selected sensor exists in the generated database.
- [ ] Run the query without EXPLAIN QUERY PLAN and inspect actual values.
- [ ] Check that the first four rows use shorter windows and later rows use up to five readings.
- [ ] Run EXPLAIN QUERY PLAN and record SCAN/SEARCH and index details.
- [ ] Compare the result with a small hand-checkable subset or an independently written query.
- [ ] Check timestamp ordering and duplicate timestamp behavior.

## My actual AI-use record

- Assistant/model and date: [fill in]
- Exact prompt used: [paste it]
- Generated suggestion: [summarise or link it]
- What I changed: [fill in]
- How I verified correctness: [actual SQL/output]
- What was wrong or incomplete: [fill in; if nothing, explain the checks that support that conclusion]

Do not present this worksheet as evidence of an AI interaction until you have completed it.
