"""Tests for log_alert.py."""

import json
from pathlib import Path

import pytest

import log_alert as la

LOGS = Path(__file__).parent / "logs"


def entry(status=200, ms=50.0):
    return {"status": status, "duration_ms": ms}


def write_log(tmp_path, lines):
    path = tmp_path / "app.jsonl"
    path.write_text("\n".join(lines) + "\n")
    return path


def test_load_entries_keeps_good_lines(tmp_path):
    path = write_log(
        tmp_path,
        [
            json.dumps({"status": 200, "duration_ms": 12.5, "path": "/"}),
            json.dumps({"status": 500, "duration_ms": 900}),
            "",
            "Traceback (most recent call last):",
            json.dumps({"status": "200", "duration_ms": 10}),
            json.dumps({"status": 200}),
            json.dumps([200, 10]),
            json.dumps({"status": 200, "duration_ms": True}),
        ],
    )
    entries, bad = la.load_entries(path)
    assert [e["status"] for e in entries] == [200, 500]
    assert bad == 5


def test_error_rate():
    entries = [entry(200), entry(500), entry(503), entry(404)]
    assert la.error_rate(entries) == 0.5
    assert la.error_rate([]) == 0.0


@pytest.mark.parametrize("pct,expected", [(50, 50), (95, 100), (100, 100), (10, 10), (51, 60)])
def test_percentile_nearest_rank(pct, expected):
    values = [100, 10, 90, 20, 80, 30, 70, 40, 60, 50]
    assert la.percentile(values, pct) == expected


def test_percentile_of_one_value():
    assert la.percentile([42.0], 95) == 42.0


@pytest.mark.parametrize("values,pct", [([], 95), ([1, 2], 0), ([1, 2], 101)])
def test_percentile_bad_input(values, pct):
    with pytest.raises(ValueError):
        la.percentile(values, pct)


def test_check_healthy():
    assert la.check([entry(200, 40)] * 100, 0.02, 500) == []


def test_check_error_rate_alert():
    entries = [entry(200)] * 90 + [entry(500)] * 10
    alerts = la.check(entries, 0.02, 500)
    assert len(alerts) == 1 and "Error rate" in alerts[0]


def test_check_latency_alert():
    entries = [entry(200, 40)] * 90 + [entry(200, 2000)] * 10
    alerts = la.check(entries, 0.02, 500)
    assert len(alerts) == 1 and "95th percentile" in alerts[0]


def test_check_both_alerts():
    entries = [entry(500, 3000)] * 10
    assert len(la.check(entries, 0.02, 500)) == 2


def test_check_empty_log_is_an_alert():
    assert la.check([], 0.02, 500) == ["No requests were logged."]


def test_limit_is_not_an_alert():
    entries = [entry(200)] * 98 + [entry(500)] * 2
    assert la.check(entries, 0.02, 500) == []


def test_main_on_the_healthy_log(capsys):
    assert la.main([str(LOGS / "healthy.jsonl")]) == 0
    assert "OK: no alerts." in capsys.readouterr().out


def test_main_on_the_incident_log(capsys):
    assert la.main([str(LOGS / "incident.jsonl")]) == 1
    assert capsys.readouterr().out.count("ALERT:") == 2


def test_main_with_looser_limits(capsys):
    assert (
        la.main([str(LOGS / "incident.jsonl"), "--max-error-rate", "0.5", "--max-p95-ms", "5000"])
        == 0
    )


def test_main_missing_file():
    assert la.main(["no-such-file.jsonl"]) == 2
