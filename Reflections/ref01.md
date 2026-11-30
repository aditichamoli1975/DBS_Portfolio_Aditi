# Reflection 1


# Reflection template

> Copy this file to `ref01.md`, `ref02.md`, … and replace each `[short description here]`
> with your answer. Keep each section short — a few sentences is plenty.

## Take-away

What do you want to remember? What would be your advice?

We want to remember how embedded databases like SQLite remove the overhead of managing a database server for local and edge applications.

## What was good?

Practicing SQL mechanics with SQL, setting up Python 3.14 reproducibly in one command using `uv` worked seamlessly. Observing the underlying database structure using `sqlite3` shell commands like `.schema` and `.timer` was good.

## What was difficult?

Where did you struggle? What was the root cause?

Interpreting the output of `EXPLAIN QUERY PLAN` and spotting the logical mistake in the LLM's "overnight" time filter was challenging initially. The root cause was that the AI but it ended up working at the end.
## Exploration and show stoppers

Was there any good/fun “struggling” or exploration?
Anything where you should reach out to peers or instructors?

The struggle was everything looked and sound surreal to us but that was also the fun part now that we think and talk about it.

## Interaction with peers and instructors

My Task Pod members Rithwik and Aditi and I coordinated role assignments effectively. We verified each other's environment setups, terminal command outputs, and repository links to ensure consistency. And we also became good friends.

## How did you verify AI suggestions?

What did you ask an AI, and how did you check the answer against a datasheet,
a measurement, a packet capture, or a live test? Where was it wrong?

We asked the AI for a query to calculate overnight average spindle load per machine. Running `EXPLAIN QUERY PLAN` revealed a full table scan (`SCAN TABLE`). Furthermore, checking the filtered row counts on real data showed that the AI's `time(ts) >= '18:00:00'` condition omitted the 00:00–06:00 time window, which flipped the top machine ranking when corrected. 

## Help and extra work

Who helped you, gave feedback, and was it valuable?
Who did you help? Did you present, implement, make a PR, or fix something crucial for the class?

Our pod lead, Rithwik, helped verify toolchain setup commands and terminal logs. 
