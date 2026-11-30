"""Regression tests for the Module 1 telemetry quality audit."""
from __future__ import annotations

import sqlite3
import unittest

from Module01.quality_audit import audit


class TelemetryAuditTests(unittest.TestCase):
    def setUp(self) -> None:
        self.connection = sqlite3.connect(":memory:")
        self.connection.execute(
            """
            CREATE TABLE sensor_readings (
                sensor_id TEXT,
                building TEXT,
                room TEXT,
                metric TEXT,
                value REAL,
                unit TEXT,
                recorded_at TEXT
            )
            """
        )

    def tearDown(self) -> None:
        self.connection.close()

    def add_reading(
        self,
        sensor: str | None,
        metric: str | None,
        value: float | None,
        unit: str | None,
        timestamp: str = "2026-01-01 10:00:00",
    ) -> None:
        self.connection.execute(
            """
            INSERT INTO sensor_readings
                (sensor_id, building, room, metric, value, unit, recorded_at)
            VALUES (?, 'Building A', 'Room 1', ?, ?, ?, ?)
            """,
            (sensor, metric, value, unit, timestamp),
        )

    def test_valid_readings_pass(self) -> None:
        self.add_reading("S1", "temperature", 21.5, "C")
        result = audit(self.connection)
        self.assertTrue(result.passed)
        self.assertEqual(result.rows, 1)

    def test_unknown_metric_is_reported(self) -> None:
        self.add_reading("S1", "pressure", 101.0, "kPa")
        result = audit(self.connection)
        self.assertEqual(result.unknown_metrics, 1)
        self.assertFalse(result.passed)

    def test_unit_mismatch_is_reported(self) -> None:
        self.add_reading("S1", "temperature", 21.5, "F")
        result = audit(self.connection)
        self.assertEqual(result.unit_mismatches, 1)

    def test_out_of_range_value_is_reported(self) -> None:
        self.add_reading("S1", "humidity", 120.0, "%")
        result = audit(self.connection)
        self.assertEqual(result.out_of_range, 1)

    def test_missing_required_value_is_reported(self) -> None:
        self.add_reading(None, "temperature", 21.5, "C")
        result = audit(self.connection)
        self.assertEqual(result.missing_required, 1)

    def test_duplicate_count_is_excess_rows(self) -> None:
        self.add_reading("S1", "temperature", 20.0, "C")
        self.add_reading("S1", "temperature", 21.0, "C")
        self.add_reading("S1", "temperature", 22.0, "C")
        result = audit(self.connection)
        self.assertEqual(result.duplicate_rows, 2)

    def test_empty_database_does_not_pass(self) -> None:
        result = audit(self.connection)
        self.assertEqual(result.rows, 0)
        self.assertFalse(result.passed)


if __name__ == "__main__":
    unittest.main()
