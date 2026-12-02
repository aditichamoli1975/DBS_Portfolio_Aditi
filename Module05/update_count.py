"""Count affected records for a site change in flat and normalized designs."""
from pathlib import Path
import sqlite3

DATABASE = Path(__file__).with_name("normalize.db")
TARGET_MACHINE = "cnc-02"


def main() -> None:
    if not DATABASE.exists():
        raise SystemExit("Missing normalize.db; run the Module 5 pipeline first.")

    with sqlite3.connect(DATABASE) as connection:
        flat_matches = connection.execute(
            "SELECT COUNT(*) FROM flat_jobpart WHERE machine_id = ?",
            (TARGET_MACHINE,),
        ).fetchone()[0]
        normalized_matches = connection.execute(
            "SELECT COUNT(*) FROM machine WHERE machine_id = ?",
            (TARGET_MACHINE,),
        ).fetchone()[0]

    print(f"Machine selected: {TARGET_MACHINE}")
    print(f"Rows carrying the site value in the flat design: {flat_matches}")
    print(f"Machine records carrying the site value after normalization: {normalized_matches}")
    print("These are counts of rows that would need the attribute change; no data was modified.")


if __name__ == "__main__":
    main()
