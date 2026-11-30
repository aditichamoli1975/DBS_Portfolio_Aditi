-- SQL statements for the Module 1 SQLite shell tour.
-- Run after opening Module01/tour.db in sqlite3.

DROP TABLE IF EXISTS room_sample;
CREATE TABLE room_sample (
    room_id INTEGER PRIMARY KEY,
    building TEXT NOT NULL,
    room_name TEXT NOT NULL,
    temperature_c REAL NOT NULL CHECK (temperature_c BETWEEN -10 AND 50)
) STRICT;

INSERT INTO room_sample (building, room_name, temperature_c) VALUES
    ('Building A', 'Room 101', 22.5),
    ('Building A', 'Room 202', 25.0),
    ('Building B', 'Laboratory 1', 19.8);

SELECT building, COUNT(*) AS rooms,
       ROUND(AVG(temperature_c), 1) AS average_temperature_c
FROM room_sample
GROUP BY building
ORDER BY building;

SELECT room_name, temperature_c
FROM room_sample
WHERE temperature_c > 21.0
ORDER BY temperature_c DESC;
