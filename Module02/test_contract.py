"""Smoke tests for the Module 2 Pydantic/SQLAlchemy contract.

Run from repository root:
    uv run python Module02/test_contract.py
"""
from pydantic import ValidationError

from contract import Machine, Technician, Part, MaintenanceJob, metadata


def must_reject(factory, label: str) -> None:
    try:
        factory()
    except ValidationError:
        print(f"PASS: rejected {label}")
    else:
        raise AssertionError(f"Expected validation failure for {label}")


def main() -> None:
    Machine(
        machine_id=1,
        serial_no="SN-88120",
        site="Gütersloh",
        installed="2019-03-11",
    )
    Technician(technician_id=1, name="Beier")
    Part(part_no="P-1001", description="Bearing", unit_price="12.50")
    MaintenanceJob(
        job_id=1,
        machine_id=1,
        technician_id=1,
        done_on="2026-03-01",
        part_nos=["P-1001"],
    )

    must_reject(
        lambda: Machine(
            machine_id=2,
            serial_no="XX-1",
            site="Bielefeld",
            installed="2020-01-01",
        ),
        "serial number without SN- prefix",
    )
    must_reject(
        lambda: Machine(
            machine_id=3,
            serial_no="SN-123",
            site="Bielefeld",
            installed="not-a-date",
        ),
        "invalid installation date",
    )
    must_reject(
        lambda: Part(
            part_no="P-9999",
            description="Bad part",
            unit_price="-1.00",
        ),
        "non-positive part price",
    )

    required_tables = {"machine", "technician", "part", "maint_job", "job_part"}
    assert required_tables.issubset(metadata.tables)
    job_columns = set(metadata.tables["maint_job"].c.keys())
    assert "technician_id" in job_columns

    job_foreign_keys = {
        fk.target_fullname for fk in metadata.tables["maint_job"].foreign_keys
    }
    assert job_foreign_keys == {"machine.machine_id", "technician.technician_id"}

    print("PASS: schema contains all five tables and required foreign keys.")


if __name__ == "__main__":
    main()
