# Project 3: Analyzing Log Files

*SDEV 2300, Module 4. These instructions match the Canvas assignment. Canvas has the due date and the rubric.*

## What you will do

Logs are how you find out what a system actually did. The `logs` folder holds one day of logs from the Mustang Events staging server: `access.log`, the web server's record of every request (in the standard combined log format), and `app.log`, the application's own messages. Something went wrong that afternoon. In Part 1 you investigate with shell pipelines; in Part 2 you turn the investigation into a reusable tool.

## Reading one access log line

**Example line**

```
10.0.1.12 - - [14/Jan/2027:14:05:09 -0700] "GET /api/events HTTP/1.1" 200 528 "-" "curl/8.5.0"
```

From left to right: the client IP address, two unused fields, the time, the request (method, path, and protocol), the status code, the response size in bytes, the referring page, and the client program. With the default whitespace splitting in `awk`, the IP is `$1`, the path is `$7`, and the status is `$9`.

## Part 1: Investigate with pipelines (answers.txt)

**Questions about the logs**

| Question | What to find |
|---|---|
| q1 | How many lines are in `access.log`? |
| q2 | How many requests returned a server error (a status from 500 to 599)? |
| q3 | Which IP address made the most requests? |
| q4 | Which path received the most `404` responses? |
| q5 | During which hour of the day (two digits, 00 to 23) were the most requests made? |
| q6 | How many `ERROR` lines are in `app.log`? |
| q7 | What is the most common error message in `app.log` (the text after `mustang_events: `)? |

Record each pipeline in `pipelines.md` with one sentence explaining how it works. Check your answers with `python -m pytest -v test_answers.py`; as in Project 1, the answers are stored as hashes.

## Part 2: A reusable report (log_report.py)

Complete the functions in `log_report.py`. The tests in `test_log_report.py` define exactly what each must do: `parse_line` turns one line into a dictionary (or `None` for a damaged line), `read_log` reads a file and counts damaged lines, `status_summary` counts 2xx to 5xx responses, `top` finds the most common values, `error_rate` computes the share of server errors, and `busiest_hour` finds the peak hour. Then run `python log_report.py` to print the full report.

## Part 3: What happened? (incident.md)

In `incident.md`, write a short incident summary (about half a page) for your team lead: what went wrong, when it started and stopped, how many requests were affected, what the application log says the cause was, and one thing you noticed in the logs that looks suspicious but is unrelated (hint: look at the 404s). Back up every claim with a number from your report or pipelines.

## Steps

1. Create a branch named `p03-logs` and change into the `p03-logs` folder.
2. Complete Part 1 and commit. Then complete Part 2 until `python -m pytest -v` passes all 20 tests, and commit. Then write Part 3.
3. Push, open a pull request, and merge it.

## What to submit

Submit the URL of your merged pull request.
