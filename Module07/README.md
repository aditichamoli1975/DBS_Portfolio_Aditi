# Module 7 — Final Project: WeatherSense

**Official brief:** [Module 7 — Final Project Studio](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/07-final-project-studio.md)  
**Assessment requirements:** [Syllabus — Final Project Requirements](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/syllabus.md#final-project-requirements-5-points)

The WeatherSense project is maintained in its own repository so that the final-project code and this technical learning portfolio are not mixed together.

**Project repository:** [Dummy_Databases-Project](https://github.com/aditichamoli1975/Dummy_Databases-Project)

## Project summary

WeatherSense is a small local-first sensor-data application. The separate repository contains a CSV input, a Python loader, SQLite examples, Pydantic validation, DuckDB analysis, a local command-line viewer, and supporting architecture, plan, contribution and presentation notes.

The current sample is small and software-based. It should not be described as a live physical sensor deployment or a production monitoring service.

## Official criteria mapped to current project evidence

| Syllabus criterion | Existing evidence in the project repository | Remaining work before claiming completion |
|---|---|---|
| 1. Embedded database and real schema | SQLite exercises and [architecture](https://github.com/aditichamoli1975/Dummy_Databases-Project/blob/main/Module07/architecture.md) | Verify the final schema and relationship in a clean run |
| 2. Reproducible real-world ingestion | CSV loader and sample CSV | Clarify whether the source is real or synthetic; the current sample is not a continuous sensor feed |
| 3. Measured index proof | Module 3 benchmark script and query-plan comparison | Run locally and retain before/after plan and timing for the same non-trivial dataset |
| 4. Parameterization and security | Parameterized SQL examples and injection demonstration | Run the security test and retain actual output |
| 5. Integrity and automation | CHECK, foreign-key, STRICT, generated-column and trigger examples | Run each demonstration and capture the rejected invalid input |
| 6. Evaluation | Benchmark scripts and module results | Replace any stale/reference values with local timings, row counts, versions and storage evidence |
| 7. Reliability and reachable interface | [Local WeatherSense CLI](https://github.com/aditichamoli1975/Dummy_Databases-Project/blob/main/Module07/run_weathersense.py) | Demonstrate a clean rebuild, a successful query and graceful handling of a missing database |

## Planning and presentation evidence

The project repository also contains:
- [Architecture and data model](https://github.com/aditichamoli1975/Dummy_Databases-Project/blob/main/Module07/architecture.md)
- [Delivery plan](https://github.com/aditichamoli1975/Dummy_Databases-Project/blob/main/Module07/plan.md)
- [Individual contribution record](https://github.com/aditichamoli1975/Dummy_Databases-Project/blob/main/Module07/individual-contribution.md)
- [Presentation outline](https://github.com/aditichamoli1975/Dummy_Databases-Project/blob/main/Module07/presentation.md)

The plan still needs real dates. The contribution record should describe only work that can be evidenced. If the project team cannot coordinate, the author should ask the instructor how the individual contribution and presentation will be assessed rather than assuming a solo arrangement has been approved.

## Final-project completion checklist

- [ ] Name the stakeholder and explain why the problem matters to at least one team member
- [ ] Complete the charter, team roles, backlog and dated requirements plan
- [ ] Rebuild the database and ingestion path from a clean environment
- [ ] Capture the enforced relationship and domain constraint
- [ ] Capture index before/after query plans and timings
- [ ] Run the injection self-test and verify bound parameters
- [ ] Capture a trigger or generated-column demonstration
- [ ] Record local evaluation results and limitations
- [ ] Demonstrate the interface and a graceful failure case
- [ ] Complete the project report, demo plan and individual contribution evidence
- [ ] Rehearse the live demo and prepare for the individual discussion

Keep the final-project files in their existing repository. This page is a navigation and assessment map, not a duplicate copy of the project.

## Project boundary and individual evidence

WeatherSense is the applied project that brings several course ideas together: local persistence, structured validation, ingestion, analytical queries and a runnable interface. Its implementation remains in the separate project repository; this portfolio page maps the project to the syllabus and records what evidence is still required.

I will distinguish team-level artefacts from my own contribution. The individual-contribution record should name the files or decisions I personally worked on and link to commits or other verifiable evidence. A planned feature is not a completed feature, and a sample CSV is not evidence of a live sensor deployment. The final presentation should demonstrate a clean rebuild, a representative query and one failure case, using the actual project state at submission time.
