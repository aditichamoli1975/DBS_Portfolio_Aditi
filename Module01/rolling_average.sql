-- Task 7: inspect the plan for a five-reading rolling average.
-- Generate Module01/campus_telemetry.db before running this file.

EXPLAIN QUERY PLAN
SELECT
    sensor_id,
    recorded_at,
    value,
    AVG(value) OVER (
        PARTITION BY sensor_id
        ORDER BY recorded_at
        ROWS BETWEEN 4 PRECEDING AND CURRENT ROW
    ) AS rolling_avg_value
FROM sensor_readings
WHERE sensor_id = 'BLD_A_R101_TEMP'
ORDER BY recorded_at;

-- Run the same SELECT without EXPLAIN QUERY PLAN to inspect values.
SELECT
    sensor_id,
    recorded_at,
    value,
    AVG(value) OVER (
        PARTITION BY sensor_id
        ORDER BY recorded_at
        ROWS BETWEEN 4 PRECEDING AND CURRENT ROW
    ) AS rolling_avg_value
FROM sensor_readings
WHERE sensor_id = 'BLD_A_R101_TEMP'
ORDER BY recorded_at;
