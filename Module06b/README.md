# Module 6b — Choosing Storage for Different Workloads

This folder records the storage-engine comparison and the decision it supports. It separates three kinds of material so that a reader can tell what is reproducible, what is a course example, and what still needs evidence from my own class session.

## Evidence map

| Question | Where to look | What the file can establish |
|---|---|---|
| What changes when a database is shared over a network? | [Lab notes](lab.md), [SQLite lock demonstration](concurrency_sqlite.py) | The local script demonstrates SQLite's writer-lock behaviour. It does not establish what happened on the course PostgreSQL server. |
| When is JSON useful inside a relational database? | [JSON benchmark](json_bench.py), [lab notes](lab.md), [captured plan](json_bench-output.txt) | The script compares two expressions and prints their query plans. The checked-in output is a reproducibility example, not a personal-machine measurement. |
| Is a key-value store preferable for session state? | [Key-value benchmark](kv_compare.py), [lab notes](lab.md), [captured timings](kv-compare-output.txt) | The script measures one generated workload. Timing and the selected `shelve` backend depend on the machine and Python build. |
| Which engine fits each part of the application? | [Decision record](decision-record.md) | A provisional design argument tied to workload requirements and the evidence currently available. |
| What project was agreed in class? | [Project ticket](project-ticket.md) | A structured place to record the actual ticket; it must not be completed from assumptions. |

## How to read the current status

The scripts are available to reproduce the exercises, but their presence does not mean every experiment has been run on my computer. The checked-in JSON plan, key-value timings and backend note are explicitly labelled as reference output from another environment. They must not be quoted as my local results.

The following evidence is still required before this module can be described as complete:

- the connection/query and concurrency observation from the authorised course environment, if that activity was completed;
- a local run of the JSON and key-value scripts, including the actual Python/OS context and detected `shelve` backend;
- the question raised during the pod defence and the response or resulting change;
- the real project ticket agreed in class;
- a reflection based on what I actually did and learned.

If an activity did not happen or the course server was unavailable, I will say so rather than substitute an imagined result. The local SQLite concurrency script is a separate, narrower demonstration.

## Reproducing the local examples

From the repository root in Windows PowerShell:

```powershell
python Module06b/json_bench.py
python Module06b/kv_compare.py
python Module06b/concurrency_sqlite.py
python -c "import dbm; print(dbm.whichdb('Module06b/sessions'))"
```

[run_local.ps1](run_local.ps1) runs the three scripts and saves local output files. Review those files before using any numbers in the lab or decision record.

Generated databases and `shelve` backend files are local artefacts; do not commit them. Never put database credentials in this repository.

## Source and attribution

The JSON and key-value exercises follow the examples supplied in the [HSBI Databases course module materials](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/06b-polyglot-persistence.md). Their similarity to another student's implementation is not, by itself, evidence of shared student authorship. The analysis, measured results, project record and reflection in this portfolio must be supported by my own work and observations.
