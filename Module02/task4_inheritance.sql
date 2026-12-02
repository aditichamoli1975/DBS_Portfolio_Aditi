-- Module 2, Task 4: map a disjoint, complete Machine specialization.
-- Course source: https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/02-data-contracts-and-legacy-schemas.md
.headers on
.mode column
PRAGMA foreign_keys = ON;

.print 'Option A: one relation with a discriminator'
DROP TABLE IF EXISTS machine_single;
CREATE TABLE machine_single (
    machine_id INTEGER PRIMARY KEY,
    serial_no TEXT NOT NULL UNIQUE,
    machine_kind TEXT NOT NULL
        CHECK (machine_kind IN ('CNC_MILL', 'INJECTION_MOLDER')),
    spindle_rpm INTEGER,
    clamp_force_kn INTEGER,
    CHECK (
        (machine_kind = 'CNC_MILL'
            AND spindle_rpm IS NOT NULL
            AND clamp_force_kn IS NULL)
        OR
        (machine_kind = 'INJECTION_MOLDER'
            AND clamp_force_kn IS NOT NULL
            AND spindle_rpm IS NULL)
    )
);

INSERT INTO machine_single
    (machine_id, serial_no, machine_kind, spindle_rpm, clamp_force_kn)
VALUES
    (1, 'SN-88120', 'CNC_MILL', 12000, NULL),
    (2, 'SN-77001', 'INJECTION_MOLDER', NULL, 5000);

SELECT * FROM machine_single ORDER BY machine_id;

.print 'Option B: supertype plus one table for each subtype'
DROP TABLE IF EXISTS cnc_mill;
DROP TABLE IF EXISTS injection_molder;
DROP TABLE IF EXISTS machine_base;

CREATE TABLE machine_base (
    machine_id INTEGER PRIMARY KEY,
    serial_no TEXT NOT NULL UNIQUE,
    machine_kind TEXT NOT NULL
        CHECK (machine_kind IN ('CNC_MILL', 'INJECTION_MOLDER')),
    UNIQUE (machine_id, machine_kind)
);

CREATE TABLE cnc_mill (
    machine_id INTEGER PRIMARY KEY,
    machine_kind TEXT NOT NULL DEFAULT 'CNC_MILL'
        CHECK (machine_kind = 'CNC_MILL'),
    spindle_rpm INTEGER NOT NULL,
    FOREIGN KEY (machine_id, machine_kind)
        REFERENCES machine_base(machine_id, machine_kind)
);

CREATE TABLE injection_molder (
    machine_id INTEGER PRIMARY KEY,
    machine_kind TEXT NOT NULL DEFAULT 'INJECTION_MOLDER'
        CHECK (machine_kind = 'INJECTION_MOLDER'),
    clamp_force_kn INTEGER NOT NULL,
    FOREIGN KEY (machine_id, machine_kind)
        REFERENCES machine_base(machine_id, machine_kind)
);

INSERT INTO machine_base VALUES
    (1, 'SN-88120', 'CNC_MILL'),
    (2, 'SN-77001', 'INJECTION_MOLDER');

INSERT INTO cnc_mill (machine_id, spindle_rpm) VALUES (1, 12000);
INSERT INTO injection_molder (machine_id, clamp_force_kn) VALUES (2, 5000);

.print 'Join the supertype to its matching subtype'
SELECT
    base.machine_id,
    base.serial_no,
    base.machine_kind,
    cnc.spindle_rpm,
    molder.clamp_force_kn
FROM machine_base AS base
LEFT JOIN cnc_mill AS cnc USING (machine_id)
LEFT JOIN injection_molder AS molder USING (machine_id)
ORDER BY base.machine_id;

.print 'A CNC row cannot be stored in the injection-molder subtype'
INSERT INTO injection_molder (machine_id, clamp_force_kn) VALUES (1, 3000);

.print 'Completeness check: supertype rows without a subtype'
-- The composite foreign keys enforce type compatibility (disjointness), but
-- SQLite does not enforce that every supertype row has a subtype row at COMMIT.
-- This query detects an incomplete specialization for the application to reject.
INSERT INTO machine_base VALUES (3, 'SN-99003', 'CNC_MILL');

SELECT base.machine_id, base.machine_kind
FROM machine_base AS base
LEFT JOIN cnc_mill AS cnc USING (machine_id)
LEFT JOIN injection_molder AS molder USING (machine_id)
WHERE cnc.machine_id IS NULL
  AND molder.machine_id IS NULL;

-- Design note:
-- Option A enforces both completeness and disjointness with one row-level CHECK.
-- Option B enforces subtype/type compatibility, but completeness needs a
-- transaction-level application check or a different schema strategy.
