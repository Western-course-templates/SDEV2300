"""Summarize a web server access log in the combined log format.

Complete each function marked TODO. The tests in test_log_report.py describe
exactly what each one must do. Run them with: python -m pytest -v
"""

import re
import sys
from collections import Counter  # noqa: F401  (you will need this)
from datetime import datetime  # noqa: F401  (you will need this)

# A regular expression for one line. You may use it, change it, or write your own.
LINE = re.compile(r'^(\S+) \S+ \S+ \[([^\]]+)\] "(\S+) (\S+) [^"]*" (\d{3}) (\d+|-)')


def parse_line(line):
    """Return a dict for one log line, or None if the line is not in the expected format."""
    # TODO: write parse_line
    raise NotImplementedError


def read_log(path):
    """Return (entries, bad_lines) for the log file at path. Blank lines are ignored."""
    # TODO: write read_log
    raise NotImplementedError


def status_summary(entries):
    """Count responses by class: 2xx, 3xx, 4xx, and 5xx."""
    # TODO: write status_summary
    raise NotImplementedError


def top(entries, field, n=5):
    """Return the n most common values of field as (value, count), most common first.

    Ties are broken by value, in ascending order.
    """
    # TODO: write top
    raise NotImplementedError


def error_rate(entries):
    """Return the fraction of responses that were server errors (5xx), rounded to 3 places."""
    # TODO: write error_rate
    raise NotImplementedError


def busiest_hour(entries):
    """Return the hour of the day (0 to 23) with the most requests, or None if there are none."""
    # TODO: write busiest_hour
    raise NotImplementedError


def main(argv=None):
    """Print a report for the log file named on the command line (default logs/access.log)."""
    argv = sys.argv[1:] if argv is None else argv
    path = argv[0] if argv else "logs/access.log"
    entries, bad = read_log(path)
    print(f"Requests: {len(entries)} ({bad} malformed lines skipped)")
    for key, count in status_summary(entries).items():
        print(f"  {key}: {count}")
    print(f"Server error rate: {error_rate(entries):.1%}")
    print(f"Busiest hour: {busiest_hour(entries):02d}:00")
    print("Top paths:")
    for path_, count in top(entries, "path"):
        print(f"  {count:5d}  {path_}")
    print("Top client IPs:")
    for ip, count in top(entries, "ip"):
        print(f"  {count:5d}  {ip}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
