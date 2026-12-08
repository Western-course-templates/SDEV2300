# Project 6: Troubleshooting a Broken Pipeline

*SDEV 2300, Module 7. These instructions match the Canvas assignment. Canvas has the due date and the rubric.*

## What you will do

A teammate wrote `broken-pipeline.yml` for this copy of the app, but it has never worked. There are **seven** problems: some in the workflow file, at least one in the code. Your job is to find and fix all of them using the evidence GitHub gives you, not guesswork, and to document each one the way a professional would.

## Rules

- Fix one problem per commit, and push after each fix so you can see what the next error is.
- For each problem, record the evidence first: the exact error line from the log or the Actions page. Then fix it.
- Do not rewrite the workflow from scratch or copy it from Project 5. The point is to practice diagnosis.
- Do not change the test files.

## Steps

1. Create a branch named `p06-pipeline`. Copy `broken-pipeline.yml` to `.github/workflows/p06-pipeline.yml`, commit, and push.
2. Open the **Actions** tab. Some problems stop the workflow from running at all; GitHub reports those on the Actions page or next to the commit. Others appear inside a failed step's log. If nothing seems to happen after a push, that is a clue too: ask yourself why the workflow did not start.
3. Fix the problems one at a time. After each fix, add a row to `troubleshooting-log.md`: the symptom, the evidence (exact error line), the cause, the fix, and the commit.
4. Keep going until the workflow passes. Then open a pull request into `main` and merge it.
5. At the bottom of `troubleshooting-log.md`, add a short **Prevention** section: which of these problems could a tool have caught before you pushed? (Look up actionlint and the YAML extension for VS Code.)

## Reading workflow logs

- On a run's page, the failed job is marked; open it, and the failed step expands automatically. Read from the first line marked as an error (in a downloaded log it starts with `##[error]`), not the last line.
- Use the log's search box to jump to words like `error` or `not found`.
- The **...** menu on a job lets you download the full log as text, which works well with a screen reader or text search.
- When a run fails before any step starts, the error is shown on the run's summary page instead of in a step.

## What to submit

Submit the URL of your merged pull request and the URL of the first passing run.
