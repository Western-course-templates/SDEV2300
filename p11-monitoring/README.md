# Project 11: Monitoring and Diagnosing Automation Problems

*SDEV 2300, Module 13. These instructions match the Canvas assignment. Canvas has the due date and the rubric.*

## What you will do

When automation fails, the log is usually the only witness. In Part A you diagnose five real-looking failed runs from a teammate's pipelines, the way you would on an on-call shift. In Part B you build the kind of monitoring check that catches problems after a deployment: a script that reads the app's structured (JSON) log and raises an alert when errors or slow responses cross a limit.

## Part A: Diagnose five failed runs (diagnosis.md)

The `ci-logs` folder holds the raw logs of five failed runs, saved as plain text (color codes removed so they read well in any editor or screen reader). For each run, fill in the table in `diagnosis.md`: which step failed, the single most important line of evidence (copied exactly), the root cause, the fix, and how to prevent it next time. Some logs end with a note in parentheses giving context that the log alone does not show. Finish with a short paragraph on the patterns you see across all five.

Search the logs instead of reading every line: `grep -n -i -E "error|failed|not found" ci-logs/run-1.txt` lists the suspicious lines with their line numbers.

## Part B: A log alert (log_alert.py)

Each line of `logs/healthy.jsonl` and `logs/incident.jsonl` is one request, recorded as JSON with its `status` and `duration_ms`. Complete the four functions in `log_alert.py`:

- `load_entries` reads the file, keeps only lines that are JSON objects with an integer `status` and a numeric `duration_ms`, and counts the rest as unreadable.
- `error_rate` returns the share of requests with a status of 500 or more.
- `percentile` computes a percentile with the nearest-rank method. The 95th percentile response time means 95% of requests were at least this fast.
- `check` returns a list of alert messages when the error rate or the 95th percentile is above its limit, or when no requests were logged.

The command-line part is already written. `python log_alert.py logs/healthy.jsonl` should report no alerts and exit 0; `python log_alert.py logs/incident.jsonl` should report two alerts and exit 1.

## Part C: Use it as a gate

Copy `monitor-workflow.yml` to `.github/workflows/p11-monitor.yml`. It runs your tests, then requires the healthy log to pass and the incident log to raise alerts. In a real pipeline, the same check would run against the logs of a newly deployed version, and an alert would trigger the rollback from Project 10.

## Steps

1. Create a branch named `p11-monitoring` and change into the folder.
2. Complete Part A and commit. Complete Part B until `python -m pytest -v` passes, and commit. Add the Part C workflow and push.
3. Open a pull request and merge it once the checks pass.

## What to submit

Submit the URL of your merged pull request.
