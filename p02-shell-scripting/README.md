# Project 2: Shell Scripting: A Backup Tool

*SDEV 2300, Module 3. These instructions match the Canvas assignment. Canvas has the due date and the rubric.*

## What you will do

Backups are one of the first jobs administrators automate. You will finish `backup.sh`, a script that compresses a folder into a timestamped archive and deletes old backups so they do not fill the disk. Real automation is run by other programs (schedulers, pipelines), so the script must also report problems correctly through exit codes and standard error.

## Requirements

**What backup.sh must do**

| Situation | Required behavior |
|---|---|
| Usage | `backup.sh [-k KEEP] SOURCE_DIR DEST_DIR`. KEEP is how many backups of SOURCE_DIR to keep; it defaults to 5. |
| Normal run | Create `DEST_DIR/backup-NAME-YYYYMMDD-HHMMSS.tar.gz`, where NAME is the source folder's name and the archive contains that folder. Print `Created` followed by the archive's path. Exit with status 0. |
| Missing destination | Create DEST_DIR, including any missing parent folders. |
| Retention | After creating the archive, delete the oldest `backup-NAME-*.tar.gz` files in DEST_DIR until only KEEP remain. Print `Removed` and the path of each one. Never delete backups of other folders. |
| Wrong number of arguments, unknown option, or a KEEP that is not a positive whole number | Print the usage message to standard error and exit with status 1. |
| SOURCE_DIR is not a folder | Print an error message to standard error and exit with status 2, without creating an archive. |
| Trailing slashes | `site/` and `site` must work the same way. |
| Quality | `shellcheck backup.sh` reports no problems. |

## Steps

1. Create a branch named `p02-backup`. From the top of your repository, install the tools if you have not already: `python -m pip install -r requirements-dev.txt` (this includes ShellCheck).
2. Change into `p02-shell-scripting` and run the tests: `python -m pytest -v`. They all fail at first.
3. Complete the TODOs in `backup.sh` one at a time, running the tests after each. Commit after each TODO with a clear message.
4. Try the script by hand: make a test folder with a few files, run `./backup.sh -k 2 testfolder backups` several times (wait a second between runs so the names differ), and list the `backups` folder after each run.
5. Run `shellcheck backup.sh` and fix anything it reports. The ShellCheck wiki explains every warning code.
6. Create `notes.md` (half a page) answering: Why do exit codes matter when a script runs inside a pipeline? What does `set -euo pipefail` do, and what could go wrong without it? Why should file names in variables always be quoted?
7. Push, open a pull request, and merge it when all 15 tests pass.

## Hints

- `getopts` reads options. `shift $((OPTIND - 1))` removes them, leaving the positional arguments in `$1` and `$2`.
- `date +%Y%m%d-%H%M%S` produces the timestamp, and the timestamps sort in time order as plain text.
- `tar -czf ARCHIVE -C PARENT NAME` archives the folder NAME found inside PARENT; `dirname` and `basename` split a path.
- `mapfile -t backups < <(find ... | sort)` reads a sorted list of files into an array, and `${#backups[@]}` is its length.
- Send error messages to standard error with `>&2`.

## What to submit

Submit the URL of your merged pull request.
