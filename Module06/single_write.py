"""Compare row-at-a-time and batched inserts in SQLite and DuckDB.

This supplementary experiment isolates insertion strategy. The full boundary
comparison, including point lookups, is in boundary.py.
"""
import statistics
import sqlite3
import time

import duckdb

ROWS = 1_000
TRIALS = 5
DATA = [(index, f"key-{index}", index * 1.5) for index in range(ROWS)]


def sqlite_trial(batch: bool) -> float:
    connection = sqlite3.connect(":memory:")
    try:
        connection.execute(
            "CREATE TABLE sample (id INTEGER PRIMARY KEY, key_text TEXT, value REAL)"
        )
        connection.execute("BEGIN TRANSACTION")
        started = time.perf_counter()
        if batch:
            connection.executemany("INSERT INTO sample VALUES (?, ?, ?)", DATA)
        else:
            for row in DATA:
                connection.execute("INSERT INTO sample VALUES (?, ?, ?)", row)
        connection.commit()
        elapsed = (time.perf_counter() - started) * 1000
        count = connection.execute("SELECT COUNT(*) FROM sample").fetchone()[0]
        if count != ROWS:
            raise AssertionError("SQLite insert count is incorrect.")
        return elapsed
    finally:
        connection.close()


def duckdb_trial(batch: bool) -> float:
    connection = duckdb.connect(":memory:")
    try:
        connection.execute(
            "CREATE TABLE sample (id INTEGER PRIMARY KEY, key_text VARCHAR, value DOUBLE)"
        )
        connection.execute("BEGIN TRANSACTION")
        started = time.perf_counter()
        if batch:
            connection.executemany("INSERT INTO sample VALUES (?, ?, ?)", DATA)
        else:
            for row in DATA:
                connection.execute("INSERT INTO sample VALUES (?, ?, ?)", row)
        connection.execute("COMMIT")
        elapsed = (time.perf_counter() - started) * 1000
        count = connection.execute("SELECT COUNT(*) FROM sample").fetchone()[0]
        if count != ROWS:
            raise AssertionError("DuckDB insert count is incorrect.")
        return elapsed
    finally:
        connection.close()


def sample_runs(function) -> list[float]:
    return [function() for _ in range(TRIALS)]


def main() -> None:
    measurements = {
        "SQLite row-by-row": sample_runs(lambda: sqlite_trial(False)),
        "SQLite executemany": sample_runs(lambda: sqlite_trial(True)),
        "DuckDB row-by-row": sample_runs(lambda: duckdb_trial(False)),
        "DuckDB executemany": sample_runs(lambda: duckdb_trial(True)),
    }

    print(f"Rows per trial: {ROWS}; trials: {TRIALS}; statistic: median")
    for label, samples in measurements.items():
        print(
            f"{label}: median={statistics.median(samples):.2f} ms; "
            f"samples={[round(value, 2) for value in samples]}"
        )


if __name__ == "__main__":
    main()
