"""Code-first contract for the repaired maintenance schema.

The application contract uses Pydantic; SQLAlchemy emits the database DDL.
Run from the repository root:
    uv run python Module02/contract.py
"""
from datetime import date
from decimal import Decimal

from pydantic import BaseModel, Field, field_validator
from sqlalchemy import (
    Column,
    Date,
    ForeignKey,
    Integer,
    MetaData,
    Numeric,
    String,
    Table,
    UniqueConstraint,
)


class Machine(BaseModel):
    machine_id: int = Field(ge=1)
    serial_no: str = Field(min_length=3)
    site: str = Field(min_length=1)
    installed: date

    @field_validator("serial_no")
    @classmethod
    def serial_has_prefix(cls, value: str) -> str:
        if not value.startswith("SN-"):
            raise ValueError("serial numbers must start with 'SN-'")
        return value


class Technician(BaseModel):
    technician_id: int = Field(ge=1)
    name: str = Field(min_length=1)


class Part(BaseModel):
    part_no: str = Field(min_length=1)
    description: str = Field(min_length=1)
    unit_price: Decimal = Field(gt=0)


class MaintenanceJob(BaseModel):
    job_id: int = Field(ge=1)
    machine_id: int = Field(ge=1)
    technician_id: int = Field(ge=1)
    done_on: date
    part_nos: list[str] = Field(default_factory=list)


metadata = MetaData()

machine_t = Table(
    "machine",
    metadata,
    Column("machine_id", Integer, primary_key=True),
    Column("serial_no", String, nullable=False),
    Column("site", String, nullable=False),
    Column("installed", Date, nullable=False),
    UniqueConstraint("serial_no", name="uq_machine_serial"),
)

technician_t = Table(
    "technician",
    metadata,
    Column("technician_id", Integer, primary_key=True),
    Column("name", String, nullable=False),
)

part_t = Table(
    "part",
    metadata,
    Column("part_no", String, primary_key=True),
    Column("description", String, nullable=False),
    Column("unit_price", Numeric(9, 2), nullable=False),
)

maint_job_t = Table(
    "maint_job",
    metadata,
    Column("job_id", Integer, primary_key=True),
    Column("machine_id", Integer, ForeignKey("machine.machine_id"), nullable=False),
    Column(
        "technician_id",
        Integer,
        ForeignKey("technician.technician_id"),
        nullable=False,
    ),
    Column("done_on", Date, nullable=False),
)

job_part_t = Table(
    "job_part",
    metadata,
    Column("job_id", Integer, ForeignKey("maint_job.job_id"), primary_key=True),
    Column("part_no", String, ForeignKey("part.part_no"), primary_key=True),
)


def demo_validation() -> None:
    from pydantic import ValidationError

    print("Valid examples:")
    print(Machine(
        machine_id=1,
        serial_no="SN-88120",
        site="Gütersloh",
        installed="2019-03-11",
    ))
    print(Technician(technician_id=1, name="Beier"))
    print(Part(part_no="P-1001", description="Ball bearing 6203", unit_price="12.50"))
    print(MaintenanceJob(
        job_id=1,
        machine_id=1,
        technician_id=1,
        done_on="2026-03-01",
        part_nos=["P-1001", "P-1002"],
    ))

    invalid_examples = [
        (
            "invalid installation date",
            lambda: Machine(
                machine_id=4,
                serial_no="SN-90000",
                site="Gütersloh",
                installed="unknown",
            ),
        ),
        (
            "serial without SN- prefix",
            lambda: Machine(
                machine_id=5,
                serial_no="XX-1",
                site="Bielefeld",
                installed="2021-07-02",
            ),
        ),
        (
            "non-positive part price",
            lambda: Part(
                part_no="P-9999",
                description="Invalid part",
                unit_price="-2.00",
            ),
        ),
    ]

    print("\nInvalid examples:")
    for label, factory in invalid_examples:
        try:
            factory()
        except ValidationError as error:
            print(f"REJECTED: {label} -> {error.errors()[0]['msg']}")
        else:
            raise AssertionError(f"Validation unexpectedly accepted: {label}")


if __name__ == "__main__":
    from sqlalchemy import create_engine
    from sqlalchemy.schema import CreateTable

    engine = create_engine("sqlite://")
    metadata.create_all(engine)

    print("Generated database DDL:")
    for table in (machine_t, technician_t, part_t, maint_job_t, job_part_t):
        print(str(CreateTable(table).compile(engine)).strip() + ";\n")

    print("--- Pydantic validation demo ---")
    demo_validation()
