# Module 6b — Experiment Notes

These notes distinguish the behaviour demonstrated by the supplied scripts from observations that must come from the actual class session or a local run. A script's expected output is not recorded here as a personal observation.

## 1. Shared database and concurrency

### Course-server activity

Complete this section only from the session or an authorised course environment.

- Database/server used (no hostnames, usernames or credentials): **Not recorded yet**
- Query or write attempted: **Not recorded yet**
- Result returned: **Not recorded yet**
- Concurrency behaviour actually observed: **Not recorded yet**
- If the activity was unavailable, explain what prevented it: **Not recorded yet**

### Local SQLite demonstration

[concurrency_sqlite.py](concurrency_sqlite.py) is a separate local exercise. It opens two SQLite connections, starts a write transaction on the first connection, and then attempts a competing write from the second. With the configured short timeout, the second writer is expected to receive a lock-related error before the first transaction commits.

This illustrates SQLite's single-writer coordination for this test. It does not measure PostgreSQL, a remote database, network latency, or the behaviour of the course server. After running the script, replace this note with the exact output and environment if the local result is used as evidence.

## 2. JSON values and expression indexes

The generated device table keeps a small set of stable relational attributes in columns and stores optional vendor metadata as JSON. The script creates an expression index for:

```sql
json_extract(meta, '$.vendor')
```

It then compares a lookup using that expression with one using SQLite's `->>` operator. The reference plan in [json_bench-output.txt](json_bench-output.txt) shows an indexed search for the first expression and a table scan for the alternate expression.

The lesson is not that one spelling is universally faster. SQLite matches an expression index to the expression used in the query; a logically related expression is not guaranteed to match the index definition. I should retain the two plans from my own run and confirm the SQLite version before treating the reference plan as local evidence.

## 3. Key-value access compared with SQLite

[kv_compare.py](kv_compare.py) performs 20,000 writes and 20,000 reads using `shelve`, then repeats a comparable access pattern with a SQLite table. The checked-in [timing output](kv-compare-output.txt) is an example from a separate environment, not a measurement from this computer. The [backend note](shelve-backend.txt) is environment-specific too.

For the local run, record:

| Item | Local observation |
|---|---|
| Operating system and Python version | **Add after running** |
| `shelve` backend reported by `dbm.whichdb` | **Add after running** |
| `shelve` write and read times | **Add after running** |
| SQLite write and read times | **Add after running** |
| Repeat count / unusual behaviour | **Add after running** |

The benchmark uses a narrow exact-key workload. A key-value interface makes direct lookup straightforward; a relational table offers SQL filtering, joins, constraints and transactions over the stored values. A fair choice depends on the operations the application actually needs, not just the fastest number in one run.

## 4. Design implications

- JSON is useful when optional attributes vary but should remain beside a relational entity. Its trade-offs include weaker per-attribute relational constraints and expression-specific indexing.
- A key-value store is a natural candidate when the dominant operation is retrieving or replacing one value by its key. It is less suitable when the application needs flexible queries across values.
- A relational database is preferable when relationships, constraints, transactions and ad hoc queries are central requirements.
- A server database can coordinate access by multiple clients, but adds network, credential, availability and operational dependencies. Those costs should be assessed using the actual server exercise, not inferred from the SQLite demonstration.

## 5. Evidence still to add

- [ ] Actual course-server query and concurrency observation, or a truthful note that it was not completed.
- [ ] Local JSON query plans and the environment used.
- [ ] Local key-value/SQLite timings and detected `shelve` backend.
- [ ] Pod defence question, response and any change to the design.
- [ ] Link to the real project ticket and the reason its storage choice fits.

Related material: [decision record](decision-record.md), [project ticket](project-ticket.md), and [Module 6b reflection](../Reflections/ref06b.md).

## Course source

The exercise topics and example implementations are based on the [official Module 6b course instructions](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/06b-polyglot-persistence.md). The notes above explain the design implications separately; personal observations remain to be supplied from actual work.
