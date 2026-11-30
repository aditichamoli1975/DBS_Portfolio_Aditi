$ErrorActionPreference = "Stop"

# Run from the repository root in PowerShell.
Write-Host "Running JSON query-plan benchmark..."
python Module06b/json_bench.py 2>&1 | Tee-Object Module06b/json_bench-output-local.txt

Write-Host "Running key-value comparison (20,000 keys)..."
python Module06b/kv_compare.py 2>&1 | Tee-Object Module06b/kv-compare-output-local.txt

Write-Host "Running SQLite two-writer lock demonstration..."
python Module06b/concurrency_sqlite.py 2>&1 | Tee-Object Module06b/concurrency-output-local.txt

Write-Host ""
Write-Host "Done. Review the *-local.txt files and paste the relevant results into lab.md."
Write-Host "Do not commit database files or credentials."
