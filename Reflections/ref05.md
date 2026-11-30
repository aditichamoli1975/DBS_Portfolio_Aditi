# Reflection 5 — Normalization and Denormalization

## Take-away

Normalization reduces repeated facts and makes updates safer, while denormalization can make a frequently used report simpler or faster. Neither design is automatically best. The choice should follow the workload and be supported by measurements.

## What went well

The recorded experiment creates a 200,000-row reporting relation and compares a normalized join with a denormalized reporting table. In the saved run, the normalized query averaged 121.876 ms and the denormalized query averaged 88.979 ms. The query plans show the normalized query joining several tables, while the denormalized query can search the reporting table using its date index.

## What was difficult

The read benchmark alone does not describe the full cost of denormalization. Repeated values need to be maintained, and that adds work to writes and creates a risk of inconsistent copies if updates are missed. I should interpret the read result together with the separate write-cost measurements and the data-integrity checks.

## Exploration and open questions

The write-cost file records 7.220 ms for the flat-table insert, 5.565 ms for the normalized insert and 4.137 ms for the report-table insert in that run. Those numbers depend on the specific script and environment. I should confirm that the compared operations insert equivalent logical data before using them to recommend a design.

## Interaction with peers and instructors

[Add the actual discussion or feedback from this module. If you worked alone, state that.]

## How I verified AI suggestions

[Record the real AI suggestion, if any, and how you checked functional dependencies, candidate keys, anomaly examples and query equivalence. If no AI was used, state that.]

## Help and extra work

[Record genuine help received or given.]

## Evidence and next step

See [Module 5](../Module05/README.md), including the normalization notes, setup, benchmark and recommendation memo. I should rerun the experiments locally, verify that both queries return the same logical result and capture database sizes as well as read and write timings.
