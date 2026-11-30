import platform
import sqlite3
import sys
from importlib.metadata import PackageNotFoundError, version

print(f"Python: {sys.version.split()[0]}")
print(f"Executable: {sys.executable}")
print(f"Platform: {platform.platform()}")
print(f"SQLite library: {sqlite3.sqlite_version}")
for package in ("duckdb", "datasette", "sqlite-utils", "pydantic", "sqlalchemy"):
    try:
        print(f"{package}: {version(package)}")
    except PackageNotFoundError:
        print(f"{package}: NOT INSTALLED")
