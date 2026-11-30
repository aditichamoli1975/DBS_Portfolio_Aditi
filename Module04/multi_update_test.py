import sqlite3
from pathlib import Path

db_path = Path(__file__).with_name("edge.db")

with sqlite3.connect(db_path) as db:
    db.executemany(
        """
        INSERT OR IGNORE INTO sensor_status
        (sensor_id, status, updated_at)
        VALUES (?, ?, ?)
        """,
        [
            (3, "normal", "2026-11-11"),
            (4, "normal", "2026-11-11"),
        ],
    )

    db.execute(
        """
        UPDATE sensor_status
        SET status = ?, updated_at = ?
        WHERE sensor_id IN (2, 3, 4)
        """,
        ("offline", "2026-11-11 21:50:00"),
    )

    db.commit()

    print(
        "Audit row count:",
        db.execute(
            "SELECT COUNT(*) FROM sensor_status_audit"
        ).fetchone()[0],
    )

    print(
        "Latest audit records:",
        db.execute(
            """
            SELECT sensor_id, old_status, new_status
            FROM sensor_status_audit
            ORDER BY audit_id DESC
            LIMIT 3
            """
        ).fetchall(),
    )
    