# Reflection 2 — Data Contracts and Legacy Schema Audits

## Take-away

A legacy schema is not just a collection of tables. It contains assumptions about the real world, and those assumptions may be missing or represented only by text values. Reconstructing the ER model helped me see why cardinality, keys and business rules must be checked against the data rather than guessed from column names.

## What went well

The Module 2 artefacts cover the main maintenance records: machines, maintenance jobs, technicians and parts. The cardinality queries examine distinct values and relationships. The defect checks look for orphan jobs, duplicate part numbers, malformed dates, non-numeric prices and comma-separated part lists. The corrected contract uses primary and foreign keys, typed values and a junction table for the many-to-many job/part relationship.

## What was difficult

The most subtle modelling decision was separating an entity from an attribute and deciding where a relationship belongs. A comma-separated list may look convenient in a spreadsheet, but it makes it difficult to enforce references or ask questions about each part independently. The EER inheritance exercise also showed that there can be more than one relational implementation, each with different constraints and query costs.

## Exploration and open questions

The Pydantic model and SQLAlchemy schema demonstrate two layers of a data contract: the application validates incoming values, while the database protects stored records. I need to check that the database constraints remain effective even when an application bypasses the Pydantic model.

## Interaction with peers and instructors

[Add the actual study discussion, feedback, and ER examples you reviewed with your pod or another pod. If you worked alone, describe that honestly.]

## How I verified AI suggestions

[Paste one actual prompt and summarise the answer. Explain which cardinality, key or constraint claim you checked using SQL or the executable contract. If no AI was used, state that.]

## Help and extra work

[Record genuine help received or given and any additional modelling or validation work.]

## Evidence and next step

See [Module 2](../Module02/README.md), especially the ER diagram, SQL audit queries and code-first contract. The next step is to rerun the scripts from a clean environment, retain the actual output and complete the personal study log.
