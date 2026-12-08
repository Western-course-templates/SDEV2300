# Project 8: Configuration, Secrets, and Docker Compose

*SDEV 2300, Module 10. These instructions match the Canvas assignment. Canvas has the due date and the rubric.*

## What you will do

The same container image should run in development, testing, and production; only its settings change. The Twelve-Factor App calls this storing configuration in the environment. In this project the Mustang Events app reads all of its settings from environment variables, refuses to start in production without a real secret key, never writes that secret to its logs, and runs under Docker Compose with a named volume so its database survives restarts.

## Part 1: config.py

**Settings load_config must read**

| Variable | Default | Rule |
|---|---|---|
| APP_ENV | development | One of development, test, or production, ignoring case and surrounding spaces. |
| PORT | 8000 | A whole number from 1 to 65535. |
| DATABASE_PATH | events.db | Must not be blank. |
| LOG_LEVEL | INFO | One of DEBUG, INFO, WARNING, or ERROR, ignoring case. |
| SECRET_KEY | dev-only-not-a-secret (outside production only) | In production it must be set and at least 16 characters long. |

Any invalid setting raises `ConfigError` with a message that names the variable. The `Config` class is already written; note how `field(repr=False)` keeps the secret out of `repr()`, and therefore out of the startup log line. The tests in `test_config.py` describe every case.

## Part 2: compose.yaml

Complete the TODOs in `compose.yaml`: publish port 8000, load settings from `.env`, set `DATABASE_PATH=/data/events.db`, mount a named volume `events-data` at `/data`, restart unless stopped, and declare the volume. `.env.example` shows what a `.env` file contains. Never commit a real `.env`; the repository's `.gitignore` already excludes it.

## Part 3: The workflow and the secret

In your repository on GitHub, open **Settings**, then **Secrets and variables**, then **Actions**, and choose **New repository secret**. Name it `APP_SECRET_KEY`. For the value, run `python -c "import secrets; print(secrets.token_urlsafe(32))"` in your terminal and paste the result. You only need to do this once; Projects 8, 10, and the final project all use it.

Then copy `config-workflow.yml` to `.github/workflows/p08-config.yml` and complete the TODOs in its `compose` job: write `.env` from the secret (stopping with a clear error if the secret is missing), start the app with `docker compose up -d --build --wait`, check that `/health` reports production, and prove that an event survives `docker compose down` and `up` because it is stored in the volume.

## Part 4: config-notes.md

1. Why should settings live in environment variables instead of in the code?
2. What is the difference between a GitHub secret and a GitHub variable, and when would you use each?
3. Open your workflow run's log and the `docker compose logs` output. Is the secret key printed anywhere? What does GitHub show in place of a secret, and why does that protection not make it safe to print secrets on purpose?
4. What would happen to the event you created if the volume were removed (`docker compose down --volumes`)? Why is that the last step of the workflow?

## What to submit

Submit the URL of your merged pull request and the URL of a passing workflow run.
