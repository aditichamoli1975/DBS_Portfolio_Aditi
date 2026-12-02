$ErrorActionPreference = "Stop"

# Run this script from any directory. All paths are resolved from the repository.
# Use the project-pinned interpreter and dependencies for every command.
$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
Push-Location $repoRoot

try {
    Write-Host "Python selected by uv:"
    uv run python --version

    Write-Host ""
    Write-Host "Running the JSON query-plan exercise..."
    uv run python Module06b/json_bench.py *> Module06b/json_bench-output-local.txt
    if ($LASTEXITCODE -ne 0) { throw "JSON benchmark failed; see its local output file." }

    Write-Host "Running the key-value comparison..."
    uv run python Module06b/kv_compare.py *> Module06b/kv-compare-output-local.txt
    if ($LASTEXITCODE -ne 0) { throw "Key-value benchmark failed; see its local output file." }

    Write-Host "Checking the shelve backend..."
    uv run python -c "import dbm; print(dbm.whichdb('Module06b/sessions'))" *> Module06b/shelve-backend-local.txt
    if ($LASTEXITCODE -ne 0) { throw "Could not inspect the shelve backend." }

    Write-Host "Running the local SQLite writer-contention illustration..."
    uv run python Module06b/concurrency_sqlite.py *> Module06b/concurrency-output-local.txt
    if ($LASTEXITCODE -ne 0) { throw "SQLite concurrency demonstration failed." }

    Write-Host ""
    Write-Host "Finished. Review the four local output files."
    Write-Host "Transfer only results you personally verified into lab.md and decision-record.md."
    Write-Host "Do not commit credentials or generated database files."
}
finally {
    Pop-Location
}
