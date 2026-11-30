# SQL Island — Module 01 Practice Record

Official exercise: https://sql-island.informatik.uni-kl.de/

This file is a structured record for the interactive course exercise. It is not proof of completion by itself.

## Topics to practise

- [ ] SELECT columns from a table
- [ ] Filter rows with WHERE
- [ ] Combine conditions with AND / OR
- [ ] Sort results with ORDER BY
- [ ] Remove duplicates with DISTINCT
- [ ] Aggregate with COUNT, MIN, MAX and AVG
- [ ] Group records with GROUP BY
- [ ] Filter groups with HAVING
- [ ] Join related tables
- [ ] Use a subquery where appropriate

## My completion notes

Fill this in after completing the interactive exercise.

- Date completed:
- Last exercise / level reached:
- One query I solved:
- One concept I found difficult:
- How I checked or corrected my solution:

## Campus practice queries

These local examples reinforce basic SQL ideas on the Module 1 dataset:

```sql
SELECT sensor_id, value, unit
FROM sensor_readings
WHERE metric = 'co2' AND value > 1000;

SELECT building, ROUND(AVG(value), 2) AS mean_temperature
FROM sensor_readings
WHERE metric = 'temperature'
GROUP BY building
ORDER BY mean_temperature DESC;

SELECT room, COUNT(*) AS high_readings
FROM sensor_readings
WHERE metric = 'temperature' AND value > 25
GROUP BY room
HAVING COUNT(*) >= 10;
```

The campus queries are supplementary practice. They do not replace completing the official interactive SQL Island exercise if it is required by the course.
