"""Run the Module 5 pipeline in the required order.

Run from repository root:
    uv run python Module05/run_lab.py
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STEPS = [
    "Module05/setup.py",
    "Module05/normalize.py",
    "Module05/validate.py",
    "Module05/benchmark.py",
    "Module05/write_cost.py",
    "Module05/storage.py",
    "Module05/update_count.py",
    "Module05/duckdb_benchmark.py",
]


def main() -> None:
    for step in STEPS:
        print(f"\n===== Running {step} =====", flush=True)
        subprocess.run([sys.executable, step], cwd=ROOT, check=True)
    print("\nModule 5 pipeline completed. Review the generated result files.")


if __name__ == "__main__":
    main()
