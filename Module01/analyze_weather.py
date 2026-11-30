import sqlite3
from pathlib import Path

db = Path(__file__).with_name("weather.db")

with sqlite3.connect(db) as connection:
    print("\nALL SENSOR READINGS")
    for row in connection.execute("""
        SELECT device_id, COUNT(*), ROUND(AVG(temperature_c), 2)
        FROM sensor_readings
        GROUP BY device_id
    """):
        print(row)

    print("\nTEMPERATURES ABOVE 21 C")
    for row in connection.execute("""
        SELECT device_id, temperature_c
        FROM sensor_readings
        WHERE temperature_c > ?
        ORDER BY temperature_c DESC
    """, (21.0,)):
        print(row)

