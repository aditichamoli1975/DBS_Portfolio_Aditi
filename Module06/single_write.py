"""Boundary microbenchmark: one-row writes in SQLite vs DuckDB.

This is a small reproducible comparison, not a production throughput benchmark.
Requires duckdb. Run from the Module06 directory.
"""
from pathlib import Path
import sqlite3
import time
import duckdb

here = Path(__file__).parent
sq = sqlite3.connect(":memory:")
sq.execute("CREATE TABLE sample(id INTEGER PRIMARY KEY, value TEXT)")
du = duckdb.connect(":memory:")
du.execute("CREATE TABLE sample(id INTEGER, value VARCHAR)")

N = 1000
t0 = time.perf_counter()
for i in range(N):
    sq.execute("INSERT INTO sample VALUES (?, ?)", (i, f"v{i}"))
sq.commit()
sqlite_ms = (time.perf_counter() - t0) * 1000

t0 = time.perf_counter()
for i in range(N):
    du.execute("INSERT INTO sample VALUES (?, ?)", [i, f"v{i}"])
duckdb_ms = (time.perf_counter() - t0) * 1000

print(f"SQLite {N} single-row inserts: {sqlite_ms:.1f} ms")
print(f"DuckDB {N} single-row inserts: {duckdb_ms:.1f} ms")
print("Compare with duckdb-notes.md; timings depend on machine and runtime.")
