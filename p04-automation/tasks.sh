#!/usr/bin/env bash
# tasks.sh: one command for every everyday task in this project.
#
# Usage: tasks.sh COMMAND [ARGS...]
#
# Read README.md, then complete each TODO. Run the tests with: python -m pytest -v test_tasks.py

set -euo pipefail

# Always work from the folder this script lives in, wherever it is run from.
cd "$(dirname "${BASH_SOURCE[0]}")"
PYTHON="${PYTHON:-python3}"

usage() {
    cat <<'TEXT'
Usage: tasks.sh COMMAND

Commands:
  help      Show this message
TEXT
    # TODO: list every command from README.md, with a one-line description of each.
}

command="${1:-help}"
shift || true

case "$command" in
    help | -h | --help) usage ;;
    # TODO: add install, lint, format, test, check, run, and clean.
    *)
        echo "Unknown command: $command" >&2
        usage >&2
        exit 1
        ;;
esac
