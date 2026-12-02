"""Demonstrate SQLite's per-connection foreign-key enforcement toggle."""
import sqlite3


def main() -> None:
    for enabled in (False, True):
        with sqlite3.connect(":memory:") as connection:
            connection.execute(
                f"PRAGMA foreign_keys = {'ON' if enabled else 'OFF'}"
            )
            actual = connection.execute("PRAGMA foreign_keys").fetchone()[0]
            expected = 1 if enabled else 0
            if actual != expected:
                raise AssertionError(
                    f"Foreign-key setting mismatch: expected {expected}, got {actual}"
                )

            connection.executescript("""
                CREATE TABLE sensor (
                    sensor_id INTEGER PRIMARY KEY
                );
                CREATE TABLE reading (
                    reading_id INTEGER PRIMARY KEY,
                    sensor_id INTEGER NOT NULL REFERENCES sensor(sensor_id)
                );
            """)

            try:
                connection.execute(
                    "INSERT INTO reading(reading_id, sensor_id) VALUES (1, 999)"
                )
                connection.commit()
            except sqlite3.IntegrityError as error:
                if not enabled:
                    raise
                print(
                    "PASS foreign_keys=ON rejected orphan reference: "
                    f"{type(error).__name__}: {error}"
                )
            else:
                if enabled:
                    raise AssertionError("Foreign keys ON should reject the orphan reference.")
                print("PASS foreign_keys=OFF accepted the orphan reference.")

    print("Module 4 foreign-key toggle test: PASS")
    print("Note: enforcement is a connection setting; enabling it does not repair earlier orphan rows.")


if __name__ == "__main__":
    main()
