# Open the portfolio draft in VS Code

This guide uses the separate branch portfolio-completion-draft. It does not merge or push anything to main.

## 1. Clone the draft branch

Open PowerShell or the VS Code terminal and run:

    git clone --branch portfolio-completion-draft https://github.com/aditichamoli1975/DBS_Portfolio_Aditi.git
    cd DBS_Portfolio_Aditi
    code .

If the code command is unavailable, open VS Code, choose File → Open Folder, and select the cloned DBS_Portfolio_Aditi folder.

## 2. Check the branch before editing

In the VS Code terminal:

    git branch --show-current
    git status

The branch name should be portfolio-completion-draft. Do not switch to main while reviewing the draft.

## 3. Create the local environment

Install uv if it is not already installed. Then run:

    uv python install 3.14
    uv sync
    uv run python uv-check.py
uv tool install litecli
uv tool install datasette
uv tool install sqlite-utils
sqlite3 --version

The first sync should create uv.lock if it is not present. The course also uses the sqlite3 command-line shell; install it for your operating system if sqlite3 --version is not recognised. Review the generated lockfile and commit it on this draft branch:

    git add uv.lock
    git commit -m "Lock the reproducible course environment"
    git push origin portfolio-completion-draft

## 4. Run Module 1

    uv run python Module01/first_database.py
    uv run python Module01/telemetry_gen.py

If the SQLite shell is installed:

    sqlite3 Module01/tour.db

At the sqlite prompt, run:

    .read Module01/tour.sql
    .headers on
    .mode column
    .schema room_sample
    .timer on
    SELECT COUNT(*) FROM room_sample;
    .dump room_sample
    .quit

Paste the real terminal output into Module01/shell-tour.txt. Run the rolling-average SQL against the generated campus_telemetry.db and paste the actual plan into Module01/telemetry-run-record.md.

## 5. Save changes on the draft branch

Use the VS Code Source Control panel to review every changed file, write a descriptive commit message, and commit. Then select Sync Changes or Push. The destination must remain portfolio-completion-draft.

Equivalent terminal commands are:

    git status
    git add .
    git commit -m "Add verified Module 1 evidence"
    git push origin portfolio-completion-draft

Do not use git push origin main. Do not merge this branch until the complete draft has been reviewed and the author has approved the merge.

## 6. Review before any merge

Check the GitHub compare page for the draft branch against main. Confirm that generated databases, credentials and personal data are not included. The draft is ready for a merge discussion only after the remaining local-run evidence and personal reflection fields have been completed.
