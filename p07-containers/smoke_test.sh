#!/usr/bin/env bash
# smoke_test.sh: quick checks that a running Mustang Events server works.
#
# Usage: smoke_test.sh BASE_URL      (for example: smoke_test.sh http://localhost:8000)
#
# Complete the TODOs. The tests in test_smoke.py start a real copy of the app and run
# this script against it: python -m pytest -v test_smoke.py

set -uo pipefail

if [[ $# -ne 1 ]]; then
    echo "Usage: $(basename "$0") BASE_URL" >&2
    exit 1
fi
BASE="${1%/}"
BODY_FILE="$(mktemp)"
trap 'rm -f "$BODY_FILE"' EXIT

# request METHOD PATH [JSON]: sets STATUS (HTTP status code, 000 if no response) and BODY.
request() {
    local method="$1" path="$2" data="${3:-}"
    local args=(-s -o "$BODY_FILE" -w "%{http_code}" -X "$method" --max-time 10)
    if [[ -n "$data" ]]; then
        args+=(-H "Content-Type: application/json" -d "$data")
    fi
    STATUS="$(curl "${args[@]}" "$BASE$path")" || STATUS="000"
    BODY="$(cat "$BODY_FILE")"
}

pass() { echo "PASS: $1"; }
fail() { echo "FAIL: $1" >&2; exit 1; }

# Example check, already done for you:
request GET /health
[[ "$STATUS" == 200 && "$BODY" == *'"ok"'* ]] || fail "GET /health returned $STATUS"
pass "GET /health is healthy"

# TODO 1: POST a new event titled "Smoke test" to /api/events and check for status 201.
# TODO 2: GET /api/events and check for status 200 and that "Smoke test" is in the body.
# TODO 3: GET / and check for status 200 and the page heading <h1>Mustang Events</h1>.

echo "All smoke tests passed."
