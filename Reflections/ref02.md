# Reflection 2 — Data Contracts and Legacy Schema Audits

> **Personal draft for Aditi to review.** The technical discussion below is based on the schema examples and scripts in this repository. Personal study-group discussion, AI use and local test outcomes are deliberately left for my own factual record.

## What I take from this module

A legacy schema contains assumptions about the real world, even when those assumptions are not declared as constraints. Looking at table and column names is not enough to reconstruct a reliable data model. I need to check candidate keys, cardinalities, nulls, duplicates and references against the actual rows.

The maintenance example makes the problem concrete. A job that stores several part numbers in one comma-separated text field is hiding a many-to-many relationship. A separate JobPart table gives each association its own row and makes it possible to enforce references. A duplicate part number or a job referencing a machine that does not exist is not just untidy data: it can make reports misleading and maintenance history difficult to trust.

## What the contract teaches me

Pydantic validation and database constraints protect different boundaries. Pydantic can reject malformed input before an application writes it. Primary keys, unique constraints, foreign keys and appropriate types protect the stored data even when another script or application writes it. The rules should agree, but application validation should not be mistaken for a substitute for database integrity.

The EER exercise also reminds me that inheritance can be mapped in more than one way. The right mapping depends on which attributes are shared, which are subtype-specific and which queries need to be efficient.

## What I still need to demonstrate

I need to rebuild the legacy fixture, run the cardinality and defect queries, and execute the Pydantic/SQLAlchemy contract tests. I should explain the impact of each defect in terms of a real query or business rule rather than only listing SQL errors. The study log should contain the sources and ER examples I actually reviewed.

## Personal evidence to add

- Two ER/EER examples I personally studied and what I learned from each: [complete]
- One constraint I tested and the exact rejected input/output: [paste local output]
- Actual study-pod discussion or instructor feedback: [record only if it happened]
- AI suggestion, if used, and the SQL/code test that checked it: [record only if it happened]

## Next step

Follow the rebuild instructions in [Module 2](../Module02/README.md) and complete the [study log](../Module02/study-log.md) using my own notes.

## What I can improve next

I can move from naming schema defects to explaining their consequences: which report or workflow becomes unreliable, how the defect enters the database, and which constraint or normalization change prevents it. I should test the application contract and database constraints separately, including a direct database write that bypasses Pydantic. For the EER alternatives, I can make the trade-off clearer by comparing subtype-specific constraints, joins and the possibility of invalid subtype combinations.

*Suggested critical-review prompt:* [Module 2 prompt in the AI prompt bank](../docs/AI_PROMPT_BANK.md#module-2--legacy-schema-and-data-contract-review).
