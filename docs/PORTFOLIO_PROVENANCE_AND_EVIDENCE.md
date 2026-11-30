# Portfolio provenance, adaptation and evidence

This repository is a course portfolio, not a claim that every exercise or starter script was invented from scratch. It brings together the official HSBI Databases learning goals, existing working exercises, and portfolio-specific documentation and improvements.

## What is course material and what is my portfolio work?

- The module sequence and assessment criteria follow the [official course module index](https://github.com/iotempire/iotempire-teaching/tree/main/full-classes/hsbi-databases-10d/modules) and [syllabus](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/syllabus.md).
- Several tasks use the course's teaching scenarios and exercise datasets, including the maintenance-schema audit, sales query workload, telemetry integrity examples and storage-engine comparisons. These are learning exercises, not independent production systems.
- Existing code and notes were carried forward from the earlier working portfolio/repository as the portfolio was organised. The earlier import/copy-style commits remain visible in Git history; they have not been rewritten or concealed.
- Portfolio-specific work includes the course-alignment review, navigation, module-specific explanations, run instructions, evidence-gap notes, reproducibility checks, Module 2 contract tests, the Module 5 runner, and the separation of WeatherSense into its own project repository.

## How I distinguish implementation from evidence

A source file shows that code is present. It does not, by itself, prove that I ran it, collected the data, participated in a discussion or completed a classroom activity.

I use these distinctions throughout the repository:

1. **Implemented:** the script, schema, query or document exists.
2. **Reproduced locally:** I ran it in my own environment and can state the software versions and commands.
3. **Evidence captured:** I saved the actual output, screenshot, query plan or measurement from that run.
4. **Personally reflected on:** I added my own explanation and, where relevant, real peer or instructor feedback.

Historical output files are labelled as reference or earlier-run evidence where appropriate. Replace them with fresh local results before making claims about current performance. Do not invent AI prompts, SQL Island progress, pod discussions, measurements, screenshots, stakeholder interviews or individual project contributions.

## Why the examples use more than one domain

The introductory modules use synthetic campus telemetry to make the ingestion-to-query path concrete. The schema-audit and normalization modules use a maintenance dataset because its machine, technician, job and part relationships make keys, cardinality and normalization easier to examine. WeatherSense is the separate applied project. Keeping these cases distinct avoids pretending that one dataset naturally demonstrates every database concept.

## Git history

The repository history is intentionally preserved. Earlier commits may have broad import or copy-oriented messages because files were initially brought into this repository together. Later changes use module-specific commit messages that describe the actual documentation or code improvement. Git history is not being rewritten merely to make the project appear older or more independently authored than it is.
