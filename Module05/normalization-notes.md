# Module 5 — Data Dependencies and Schema Design

## What the sample suggests

The flat maintenance extract repeats machine, job and part details on every job-part row. The visible patterns include:

- A job identifier is associated with one machine, technician and completion date.
- A machine identifier is associated with one site.
- A part number is associated with one price.
- A job can use several parts, and the same part can appear in many jobs.

The five-row classroom sample is useful for proposing these dependencies, but it cannot prove that they are business rules. The intended domain rules—not a small sample—must guarantee that a machine has one site, a part number has one price, and a job has one assigned machine, technician and date.

For the generated fixture, the composite pair (job_id, part_no) identifies a job-part occurrence. Neither column alone identifies that occurrence.

## Why the flat representation is awkward

**Changing a machine's site.** The site is repeated on each row for that machine. If one copy is changed and the others are not, the table can contain contradictory locations. The number of rows carrying the value grows with the machine's job history.

**Adding a part before it is used.** A flat job-part record requires a job identifier. That makes it awkward to store a part in the catalogue before a maintenance job consumes it.

**Removing the last use of a part.** If the only row containing a part is deleted with its job, the part's catalogue information can disappear too.

These are consequences of mixing several entity types in one relation, rather than problems solved by adding more repeated values.

## Decomposition used in the exercise

The normalized design separates the facts into four relations:

| Relation | Key | Facts stored there |
|---|---|---|
| Machine | machine_id | Site for each machine |
| Part | part_no | Price for each part |
| Job | job_id | Machine, technician and completion date |
| JobPart | (job_id, part_no) | Which parts belong to each job |

The foreign keys in Job and JobPart preserve the relationships. The job-part relation has a composite primary key so the same part cannot be listed twice for the same job in this model.

The SQL decomposition is in [task2-normalize.sql](task2-normalize.sql). The generated source fixture is built by [setup.py](setup.py), and [validate.py](validate.py) checks the row counts and selected dependencies after creating the reporting projection.

## Read model versus source of truth

A dashboard may repeatedly ask for a grouped total by machine, site and technician. Joining the normalized relations is conceptually clean, but it requires several joins. The reporting projection in [task3-report.sql](task3-report.sql) copies the needed attributes into one read-oriented table.

That projection is derived data. It should be rebuilt from the normalized relations or refreshed by a defined process; it should not become a second independently edited source of truth. The date index is chosen for the date-filtered query in the benchmark, not because every report table should use the same index.

## Measurements and interpretation

The benchmark scripts are designed to compare equivalent grouped results before comparing elapsed time. The SQLite benchmark records repeated samples and a median; the DuckDB exercise transfers the normalized data through temporary CSV files before querying it. Timing depends on the local environment, cache state, software versions and the exact query.

No timing in this note should be treated as a measurement from my computer until the corresponding output has been regenerated locally. The saved result files are placeholders until that run is completed.

## Discussion record

- Dependency or key question raised in the pod: **Not recorded yet**
- Alternative schema suggested: **Not recorded yet**
- What I accepted or rejected and why: **Not recorded yet**

## Course source

The decomposition exercise and workload are based on the [official HSBI Databases Module 5 instructions](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/05-normalization-vs-denormalization.md). The explanations above describe the schema choices and their consequences in my own words.
