# Project 4: Automating the Developer Workflow

*SDEV 2300, Module 5. These instructions match the Canvas assignment. Canvas has the due date and the rubric.*

## What you will do

Every project has chores: install the dependencies, check the style, run the tests, clean up. When each developer remembers them differently, mistakes slip through. Teams automate them so there is one right way to do each job, and the same commands run on every laptop and in the pipeline. This folder holds the Mustang Events app, the small web app and API you will build, test, containerize, release, and deploy for the rest of the semester.

## Part 1: tasks.sh

**Commands tasks.sh must support**

| Command | What it does |
|---|---|
| help (or no command) | Print a usage message that lists every command, and exit with status 0. |
| install | Install everything in `requirements-dev.txt` with pip. |
| lint | Run `ruff check .` and then `ruff format --check .`. Fail if either finds a problem. |
| format | Run `ruff format .` and then `ruff check --fix .`. |
| test | Run pytest quietly, passing along any extra arguments (for example, `./tasks.sh test -k health`). |
| check | Run lint, then test, stopping at the first failure. Print `All checks passed.` only if both succeed. |
| run | Start the app (`python3 app.py`). |
| clean | Delete every `__pycache__`, `.pytest_cache`, and `.ruff_cache` folder and every `.db` file, then print `Cleaned`. |
| anything else | Print `Unknown command:` and the command, then the usage, to standard error, and exit with status 1. |

The script must work no matter which folder it is run from (the starter code already changes into its own folder), and it must pass ShellCheck.

## Part 2: A pre-commit hook

Git can run a script automatically before every commit. If the script fails, the commit is blocked. Create `hooks/pre-commit` in this folder that runs `tasks.sh lint` and, if it fails, prints a helpful message and exits with status 1. Make it executable. Then turn it on for your copy of the repository:

**Run from the top of your repository**

```
git config core.hooksPath p04-automation/hooks
```

Test it: add an unused `import os` to `app.py` and try to commit. The commit should be blocked. Undo the change. In `automation.md`, paste the blocked commit's output (as text) and explain in a short paragraph how a hook like this and a CI pipeline complement each other. When you are finished with the project, you may turn the hook off with `git config --unset core.hooksPath`.

## Steps

1. Create a branch named `p04-automation` and change into the `p04-automation` folder.
2. Complete `tasks.sh`, running `python -m pytest -v test_tasks.py` as you go. Commit after each command or two.
3. Use your script for real: `./tasks.sh install`, `./tasks.sh check`, `./tasks.sh run` (then, in a second terminal, run `curl localhost:8000/health`; press Ctrl+C in the first terminal to stop the app), and `./tasks.sh clean`.
4. Complete Part 2 and `automation.md`.
5. Push, open a pull request, and merge it when all tests pass (the full suite is `python -m pytest -v`).

## What to submit

Submit the URL of your merged pull request.
