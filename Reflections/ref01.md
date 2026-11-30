# Reflection 1 — Local-First Foundations

## Take-away

The most useful idea from this block is that a database does not always need to run as a separate server. SQLite can live inside a local application and keep the data in a file, which makes the setup simpler when one device or a small number of users are working with the data. I also understand that a query returning rows is not enough: I need to check whether those rows answer the question I intended.

## What went well

I organised the first module around a reproducible campus-monitoring example. The portfolio now includes a first SQLite exercise, a deterministic telemetry generator, a CSV loader, a shell walkthrough and a rolling-average query. Keeping the generated database out of Git means another person can rebuild it from the script instead of downloading my local database file.

## What was difficult

The main point I need to practise is reading the output of EXPLAIN QUERY PLAN. SCAN and SEARCH describe different access paths, but neither label alone tells me whether a query is correct or whether it is fast enough. I need to connect the plan to the query's filter, ordering and the index definition.

## Exploration and open questions

The campus example gives me a way to ask what a facilities coordinator could learn from temperature, humidity and CO₂ readings. The data in the generator is synthetic, so it is useful for repeatable SQL exercises but cannot be used to make claims about a real building.

## Interaction with peers and instructors

[Add what actually happened in the studio: who was in your Task Pod, what you discussed, and what feedback you exchanged. If you completed the work independently, say so accurately.]

## How I verified AI suggestions

[Record the actual prompt and AI output you used for the rolling-average query. Include the query plan and the result checks you ran. If you did not use an AI assistant for this task, state that.]

## Help and extra work

[Record real help you received or gave. Do not copy another person's pod notes.]

## Evidence and next step

The implementation files are linked from [Module 1](../Module01/README.md). Before treating this module as finished, I still need to run the environment check, generate the database locally, save the actual row count/file size/timing and query-plan output, and complete the SQL Island progress record.
