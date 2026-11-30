# Refactoring notes

This note records concrete design decisions made while reviewing the portfolio. It is not a claim that every exercise originated here; course exercises and earlier working files are identified in [the provenance note](PORTFOLIO_PROVENANCE_AND_EVIDENCE.md).

## Module 1 — telemetry quality audit

The audit was adjusted to make its logic easier to inspect and extend:

- Each audit query is grouped in one function, while the command-line entry point handles file checks and reporting.
- The result is represented by an immutable dataclass, so the pass/fail rule is visible in one place.
- Unknown metric names are now counted explicitly instead of relying only on the generator's current CHECK constraint.
- Duplicate detection reports the number of excess rows, not merely the number of duplicate key groups.
- The metric limits are documented as exercise assumptions, not authoritative environmental or health thresholds.

The existing smoke test checks that the generated sample passes. A stronger follow-up would create a temporary database with one deliberately invalid row per rule and assert that each counter catches it.

## Style conventions to keep using

1. Prefer Path(__file__) for files located beside a script, so commands work from the repository root.
2. Keep scripts runnable with a clear main() entry point.
3. Put repeatable logic in functions that can be called from tests.
4. Use bound SQL parameters for values; only interpolate fixed, developer-defined SQL fragments.
5. Explain the reason for a schema or query choice, not just the command that implements it.
6. Label generated datasets and historical benchmark output accurately.
7. Keep measured results separate from expected results and from instructions.

## Commit-message convention

Use an imperative subject that describes the actual change, for example:

- Refactor telemetry audit into testable quality checks
- Document Module 5 benchmark assumptions and limitations
- Add regression coverage for maintenance contract validation

Do not use a message that implies work happened when it did not. The original import commits remain part of the repository's history; later commits describe subsequent review and development work.