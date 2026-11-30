-- Task 4 (Stretcher): EER generalization  Machine -> CnCMill | InjectionMolder
-- Disjoint (a machine is exactly one kind) and complete (no other kinds).
.headers on
.mode column
PRAGMA foreign_keys = ON;

-- ============ Alternative A: ONE table + discriminator column ============
DROP TABLE IF EXISTS machine_a;
CREATE TABLE machine_a (
    machine_id    INTEGER PRIMARY KEY,
    serial_no     TEXT NOT NULL UNIQUE,
    machine_type  TEXT NOT NULL CHECK (machine_type IN ('CNC_MILL','INJECTION_MOLDER')),
    -- CNC-only
    spindle_rpm   INTEGER,
    -- molder-only
    clamp_force_kn INTEGER,
    -- subtype columns only allowed for their own type
    CHECK (machine_type <> 'CNC_MILL'         OR clamp_force_kn IS NULL),
    CHECK (machine_type <> 'INJECTION_MOLDER' OR spindle_rpm   IS NULL)
);

INSERT INTO machine_a (serial_no, machine_type, spindle_rpm, clamp_force_kn) VALUES
  ('SN-88120','CNC_MILL',12000,NULL),
  ('SN-77001','INJECTION_MOLDER',NULL,5000);

.print '--- A: one table, NULLs for non-applicable columns'
SELECT * FROM machine_a;

-- ============ Alternative B: supertype + subtype tables (shared PK) ============
DROP TABLE IF EXISTS cnc_mill_b;
DROP TABLE IF EXISTS injection_molder_b;
DROP TABLE IF EXISTS machine_b;

CREATE TABLE machine_b (
    machine_id   INTEGER PRIMARY KEY,
    serial_no    TEXT NOT NULL UNIQUE,
    machine_type TEXT NOT NULL CHECK (machine_type IN ('CNC_MILL','INJECTION_MOLDER')),
    UNIQUE (machine_id, machine_type)           -- target for the composite FKs
);

CREATE TABLE cnc_mill_b (
    machine_id   INTEGER PRIMARY KEY,
    machine_type TEXT NOT NULL DEFAULT 'CNC_MILL' CHECK (machine_type = 'CNC_MILL'),
    spindle_rpm  INTEGER NOT NULL,
    FOREIGN KEY (machine_id, machine_type) REFERENCES machine_b (machine_id, machine_type)
);

CREATE TABLE injection_molder_b (
    machine_id     INTEGER PRIMARY KEY,
    machine_type   TEXT NOT NULL DEFAULT 'INJECTION_MOLDER' CHECK (machine_type = 'INJECTION_MOLDER'),
    clamp_force_kn INTEGER NOT NULL,
    FOREIGN KEY (machine_id, machine_type) REFERENCES machine_b (machine_id, machine_type)
);

INSERT INTO machine_b VALUES (1,'SN-88120','CNC_MILL'), (2,'SN-77001','INJECTION_MOLDER');
INSERT INTO cnc_mill_b (machine_id, spindle_rpm)        VALUES (1, 12000);
INSERT INTO injection_molder_b (machine_id, clamp_force_kn) VALUES (2, 5000);

.print '--- B: supertype joined to subtype'
SELECT m.machine_id, m.serial_no, c.spindle_rpm, i.clamp_force_kn
FROM machine_b m
LEFT JOIN cnc_mill_b c         ON c.machine_id = m.machine_id
LEFT JOIN injection_molder_b i ON i.machine_id = m.machine_id;

-- Disjointness is enforced: machine 1 is a CNC mill, so it cannot also be a molder.
.print '--- B: try to make machine 1 ALSO a molder (must fail)'
INSERT INTO injection_molder_b (machine_id, clamp_force_kn) VALUES (1, 3000);

-- Decision (write in your portfolio):
--   Ship A while there are 2-3 types with few extra columns (simpler queries, no joins).
--   Switch to B when subtypes grow many own columns / own relationships,
--   so NOT NULL can be enforced per subtype instead of leaving NULLs everywhere.
