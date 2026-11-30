# Open the DBS portfolio in VS Code

The portfolio updates have been merged into the default branch, main. This guide opens that version in a new local folder and keeps it separate from the existing WeatherSense project workspace.

## 1. Clone the portfolio into its own folder

Open PowerShell or the VS Code terminal and run:

    cd $HOME\Documents
    git clone https://github.com/aditichamoli1975/DBS_Portfolio_Aditi.git
    cd DBS_Portfolio_Aditi
    code .

If the code command is unavailable, open VS Code, choose File → Open Folder, and select the new DBS_Portfolio_Aditi folder.

Do not clone this repository over your existing WeatherSense folder or the Dummy_Databases-Project workspace. They are separate projects.

## 2. Confirm the repository and branch

    git remote -v
    git branch --show-current
    git status

The remote should point to aditichamoli1975/DBS_Portfolio_Aditi and the branch should be main. The working tree should initially be clean.

## 3. Install the course environment

Install uv if it is not already available, then run:

    uv python install 3.14
    uv sync
    uv run python uv-check.py

The project pins Python 3.14 and declares the course libraries in pyproject.toml. Running uv sync creates or updates uv.lock on your computer. The latest successful GitHub Actions run also publishes a uv-lockfile artifact; you can download it from the Actions run if you prefer, then place uv.lock in the repository root. Review the file and commit it so the resolved environment is reproducible.

Install the command-line tools used in the course:

    uv tool install litecli
    uv tool install datasette
    uv tool install sqlite-utils
    sqlite3 --version

If sqlite3 is not recognised, install the SQLite command-line shell for your operating system. Python's sqlite3 module is included with Python, but it is separate from the shell executable.

## 4. Run the Module 1 exercises

From the repository root:

    uv run python Module01/first_database.py
    uv run python Module01/telemetry_gen.py
    uv run python Module01/query_telemetry.py BLD_A_R101_TEMP
    uv run python tests/smoke_module01.py

Open the shell-tour database:

    sqlite3 Module01/tour.db

At the sqlite prompt:

    .read Module01/tour.sql
    .headers on
    .mode column
    .schema room_sample
    .timer on
    SELECT COUNT(*) FROM room_sample;
    .dump room_sample
    .quit

The generated telemetry database is synthetic learning data and is excluded from Git. Record your own row count, database size, timing and query-plan output in Module01/telemetry-run-record.md. Do not copy another machine's output and present it as your own.

## 5. Run the other module exercises

Use the run order in each module README. Module 5 has a single pipeline command:

    uv run python Module05/run_lab.py

Module 6a depends on the Module 5 database, so rebuild Module 5 first. The Module 7 WeatherSense application remains in its separate repository.

## 6. Save your own changes safely

For future work, create a feature branch before editing:

    git switch -c aditi/verified-evidence
    git status

Use the VS Code Source Control panel to review every changed file, write a descriptive commit message, and commit. Then push the branch:

    git add .
    git commit -m "Add verified portfolio evidence"
    git push -u origin aditi/verified-evidence

Open a pull request to main on GitHub after checking that no generated database files, credentials, private data or unverified results are included. Do not commit screenshots or benchmark claims unless they came from your own run.

## 7. What remains personal and must be completed honestly

The repository contains all eight reflection entries (01–05, 06a, 06b and 07) as structured first-person drafts. Read each one and change any sentence that does not match your actual understanding or work. Add real pod discussions, instructor feedback, help exchanged, AI prompts, SQL Island progress, project contribution and local benchmark evidence only when they genuinely happened.

The latest GitHub Actions run on main passed Python syntax checks, the Module 1 smoke test, the Module 2 legacy fixture audit and the Module 2 contract tests. It also generated the uv-lockfile artifact. These automated checks do not replace running the remaining modules on your own computer.
