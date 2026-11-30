"""Create and query a tiny campus-room SQLite database."""

import sqlite3
from pathlib import Path

db_path = Path(__file__).with_name("campus_intro.db")

with sqlite3.connect(db_path) as connection:
    connection.execute("""
        CREATE TABLE IF NOT EXISTS room_conditions (
            observation_id INTEGER PRIMARY KEY,
            building TEXT NOT NULL,
            room TEXT NOT NULL,
            temperature_c REAL NOT NULL
                CHECK (temperature_c BETWEEN -10 AND 50)
        )
    """)

    # Recreate the sample rows so the exercise is safe to rerun.
    connection.execute("DELETE FROM room_conditions")
    connection.executemany(
        """
        INSERT INTO room_conditions (building, room, temperature_c)
        VALUES (?, ?, ?)
        """,
        [
            ("Building A", "Room 101", 22.5),
            ("Building A", "Room 202", 25.0),
            ("Building B", "Laboratory 1", 19.8),
        ],
    )

    results = connection.execute(
        """
        SELECT building, room, temperature_c
        FROM room_conditions
        WHERE temperature_c > ?
        ORDER BY temperature_c DESC
        """,
        (21.0,),
    ).fetchall()

    print("Campus rooms above 21 degrees C:")
    for building, room, temperature in results:
        print(f"{building}, {room}: {temperature:.1f} C")

print(f"Database created successfully: {db_path.name}")
