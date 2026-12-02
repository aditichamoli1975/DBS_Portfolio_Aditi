"""Report the SQLite file size and, when available, per-object page usage."""
from pathlib import Path
import sqlite3

DATABASE = Path(__file__).with_name("normalize.db")


def main() -> None:
    if not DATABASE.exists():
        raise SystemExit("Missing normalize.db; run the Module 5 setup first.")

    with sqlite3.connect(DATABASE) as connection:
        pages = connection.execute("PRAGMA page_count").fetchone()[0]
        page_bytes = connection.execute("PRAGMA page_size").fetchone()[0]
        total_kib = pages * page_bytes / 1024
        print(f"Database file: {DATABASE}")
        print(f"Allocated database pages: {pages}")
        print(f"Page size: {page_bytes} bytes")
        print(f"Total allocated size: {total_kib:.1f} KiB")

        try:
            objects = connection.execute("""
                SELECT name, SUM(pgsize) AS bytes_used
                FROM dbstat
                GROUP BY name
                ORDER BY bytes_used DESC
            """).fetchall()
        except sqlite3.OperationalError as error:
            print(f"Per-object breakdown unavailable: {error}")
        else:
            print("Per-object allocation:")
            for name, bytes_used in objects:
                print(f"  {name}: {bytes_used / 1024:.1f} KiB")


if __name__ == "__main__":
    main()
