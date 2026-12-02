# Portfolio implementation of the official Module 6a insert/lookup boundary exercise.
# Course source: https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/06a-duckdb-analytical-engine.md
"""Compare repeated single-row writes and point lookups in SQLite and DuckDB.

This follows the Module 6a boundary exercise. Each engine gets a fresh in-memory
table per trial; the timer excludes table creation and includes the write commit.
"""
import statistics
import sqlite3
import time

import duckdb

ROWS = 1_000
TRIALS = 5


def run_sqlite() -> tuple[float, float]:
    with sqlite3.connect(":memory:") as connection:
        connection.execute(
            "CREATE TABLE sample (id INTEGER PRIMARY KEY, key_text TEXT, value REAL)"
        )
        started = time.perf_counter()
        for index in range(ROWS):
            connection.execute(
                "INSERT INTO sample VALUES (?, ?, ?)",
                (index, f"key-{index}", index * 1.5),
            )
        connection.commit()
        insert_ms = (time.perf_counter() - started) * 1000

        started = time.perf_counter()
        for index in range(ROWS):
            value = connection.execute(
                "SELECT value FROM sample WHERE id = ?",
                (index,),
            ).fetchone()[0]
            if value != index * 1.5:
                raise AssertionError("SQLite point lookup returned an unexpected value.")
        lookup_ms = (time.perf_counter() - started) * 1000
    return insert_ms, lookup_ms


def run_duckdb() -> tuple[float, float]:
    connection = duckdb.connect(":memory:")
    try:
        connection.execute(
            "CREATE TABLE sample (id INTEGER PRIMARY KEY, key_text VARCHAR, value DOUBLE)"
        )
        connection.execute("BEGIN TRANSACTION")
        started = time.perf_counter()
        for index in range(ROWS):
            connection.execute(
                "INSERT INTO sample VALUES (?, ?, ?)",
                (index, f"key-{index}", index * 1.5),
            )
        connection.execute("COMMIT")
        insert_ms = (time.perf_counter() - started) * 1000

        started = time.perf_counter()
        for index in range(ROWS):
            value = connection.execute(
                "SELECT value FROM sample WHERE id = ?",
                (index,),
            ).fetchone()[0]
            if value != index * 1.5:
                raise AssertionError("DuckDB point lookup returned an unexpected value.")
        lookup_ms = (time.perf_counter() - started) * 1000
    finally:
        connection.close()
    return insert_ms, lookup_ms


def report(label: str, values: list[float]) -> str:
    return (
        f"{label}: median={statistics.median(values):.2f} ms; "
        f"range={min(values):.2f}-{max(values):.2f} ms"
    )


def main() -> None:
    sqlite_inserts, sqlite_lookups = [], []
    duckdb_inserts, duckdb_lookups = [], []

    for _ in range(TRIALS):
        insert_ms, lookup_ms = run_sqlite()
        sqlite_inserts.append(insert_ms)
        sqlite_lookups.append(lookup_ms)

        insert_ms, lookup_ms = run_duckdb()
        duckdb_inserts.append(insert_ms)
        duckdb_lookups.append(lookup_ms)

    print(f"Rows per trial: {ROWS}; trials: {TRIALS}")
    print(report("SQLite single-row inserts", sqlite_inserts))
    print(report("DuckDB single-row inserts", duckdb_inserts))
    print(report("SQLite point lookups", sqlite_lookups))
    print(report("DuckDB point lookups", duckdb_lookups))


if __name__ == "__main__":
    main()
