# HSBI Databases Portfolio

This repository is my personal portfolio for the HSBI Databases (DBS) course. It collects my module work, source code, SQL, measured results, engineering decisions, and reflections.

The portfolio is organised around the professor's current course roadmap and syllabus. The module learning goals are the assessment contract; the suggested evidence lists are guidance, and an equivalent artefact may demonstrate a goal.

## Course roadmap and assessment

- [Official module index and session roadmap](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/00-index.md)
- [Official syllabus and assessment rules](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/syllabus.md)
- [My course-alignment and evidence-gap review](COURSE_ALIGNMENT.md)
- [Portfolio provenance, adaptation and evidence standards](docs/PORTFOLIO_PROVENANCE_AND_EVIDENCE.md)
- [Refactoring decisions and coding conventions](docs/REFACTORING_NOTES.md)

The syllabus describes project work as the assessment: the portfolio is the technical report, alongside the final-project presentation and individual discussion. The published breakdown is 11 points for Modules 1–6, 4 points for reflections and the engineering decision log, and 5 points for the final project.

## Portfolio contents

| Course block | My portfolio |
|---|---|
| Module 1 — Introduction & Local-First Foundations | [Module01](Module01/README.md) |
| Module 2 — Data Contracts & Legacy Schema Audits | [Module02](Module02/README.md) |
| Module 3 — LLM-Assisted SQL & Query Profiling | [Module03](Module03/README.md) |
| Module 4 — Data Integrity, Constraints & Edge Triggers | [Module04](Module04/README.md) |
| Module 5 — Normalization vs. Denormalization | [Module05](Module05/README.md) |
| Module 6a — Analytical Engine (DuckDB) | [Module06a evidence index](Module06a/README.md) |
| Module 6b — Polyglot Persistence & the Decision | [Module06b](Module06b/README.md) |
| Module 7 — Final Project | [Separate project pointer](Module07/README.md) |
| Learning reflections | [Reflections](Reflections/README.md) |
| Hardware and equipment notes | [Hardware](Hardware/README.md) |

## How the examples fit together

The technical exercises use two related settings: campus environmental monitoring for the introductory local-first work, and machine/maintenance data for schema auditing, integrity and performance experiments. WeatherSense is the separate final-project application linked from [Module07](Module07/README.md). Generated learning datasets are labelled as synthetic and are not presented as measurements from a real campus or factory.

## Main technologies

- Python and `uv` for a reproducible local development environment
- SQLite for embedded relational data, constraints, transactions, and query plans
- DuckDB and Parquet for analytical workloads
- SQL, Python data ingestion, benchmarking, and query profiling
- Git, GitHub, and Markdown for reproducible documentation

## How to review this portfolio

- [Open the current main branch in VS Code](docs/LOCAL_SETUP_AND_VSCODE.md) and follow the local setup instructions.

1. Start with [COURSE_ALIGNMENT.md](COURSE_ALIGNMENT.md) to see how the repository maps to the official course modules and which evidence still needs personal verification or completion.
2. Open each module README for its learning goals, tasks, artefacts, and results.
3. Read the [reflection logbook](Reflections/README.md). The entries are first-person drafts for Aditi to review and personalise; they intentionally do not invent class discussions, AI interactions, or work not yet verified.
4. Treat benchmark output as environment-specific; rerun scripts locally before relying on timing claims.
5. Do not commit generated databases, credentials, or private data. Keep rebuild scripts and text-based evidence in Git.

## Author and collaboration

This is my personal course portfolio. Pod and project-team contributions are identified in the relevant module notes; individual work and reflections should remain distinguishable.

## Separate final project

The WeatherSense final-project work remains in its own repository and is linked from [Module07](Module07/README.md). It is not merged into the technical module folders here.


## Completion support for Modules 1–6b

- [Portfolio completion run sheet](PORTFOLIO_COMPLETION_RUN_SHEET.md) — a practical checklist for local verification and evidence capture.
- [Module-specific AI critical-review prompts](docs/AI_PROMPT_BANK.md) — suggested prompts with independent verification steps; these are not presented as prompts already used.
