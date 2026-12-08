"""Check a JSON-lines application log and raise alerts when the service looks unhealthy.

Usage:
    python log_alert.py LOG_FILE [--max-error-rate 0.02] [--max-p95-ms 500]

Exit status: 0 if healthy, 1 if there are alerts, 2 if the log file cannot be read.

Complete the four functions marked TODO. test_log_alert.py describes each one.
"""

import argparse
import json  # noqa: F401  (you will need this)
import math  # noqa: F401  (you will need this)
import sys


def load_entries(path):
    """Return (entries, bad_lines) from a JSON-lines log file.

    An entry is kept only if it is a JSON object with an integer "status" and a numeric
    "duration_ms". Blank lines are ignored; anything else counts as a bad line.
    """
    # TODO: write load_entries
    raise NotImplementedError


def error_rate(entries):
    """Return the fraction of entries with a status of 500 or more (0.0 if there are none)."""
    # TODO: write error_rate
    raise NotImplementedError


def percentile(values, pct):
    """Return the pct-th percentile of values using the nearest-rank method.

    Raises ValueError for an empty list or a pct outside 0 to 100 (exclusive of 0).
    """
    # TODO: write percentile
    raise NotImplementedError


def check(entries, max_error_rate, max_p95_ms):
    """Return a list of alert messages; an empty list means the service looks healthy."""
    # TODO: write check
    raise NotImplementedError


def main(argv=None):
    """Run the check from the command line; return the exit status."""
    parser = argparse.ArgumentParser(description="Alert when an application log looks unhealthy.")
    parser.add_argument("log_file")
    parser.add_argument("--max-error-rate", type=float, default=0.02)
    parser.add_argument("--max-p95-ms", type=float, default=500.0)
    args = parser.parse_args(argv)
    try:
        entries, bad = load_entries(args.log_file)
    except OSError as error:
        print(f"Cannot read {args.log_file}: {error.strerror}", file=sys.stderr)
        return 2
    print(f"Requests: {len(entries)} ({bad} unreadable lines skipped)")
    if entries:
        print(f"Error rate: {error_rate(entries):.1%}")
        p95 = percentile([e["duration_ms"] for e in entries], 95)
        print(f"95th percentile response time: {p95:.0f} ms")
    alerts = check(entries, args.max_error_rate, args.max_p95_ms)
    for alert in alerts:
        print(f"ALERT: {alert}")
    if not alerts:
        print("OK: no alerts.")
    return 1 if alerts else 0


if __name__ == "__main__":
    sys.exit(main())
