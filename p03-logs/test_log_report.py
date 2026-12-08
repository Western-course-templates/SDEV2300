"""Tests for log_report.py."""

from datetime import timedelta
from pathlib import Path

import pytest

import log_report as lr

GOOD = (
    '10.0.1.12 - - [14/Jan/2027:14:05:09 -0700] "GET /api/events HTTP/1.1" 200 528 "-" "curl/8.5.0"'
)
ERR = '203.0.113.50 - - [14/Jan/2027:14:06:00 -0700] "POST /api/events HTTP/1.1" 503 0 "-" "x"'
NO_SIZE = '10.0.2.7 - - [14/Jan/2027:09:00:00 -0700] "GET /login HTTP/1.1" 304 - "-" "Mozilla/5.0"'


def entry(ip="10.0.0.1", path="/", status=200, hour=9):
    line = (
        f'{ip} - - [14/Jan/2027:{hour:02d}:00:00 -0700] "GET {path} HTTP/1.1" {status} 10 "-" "x"'
    )
    return lr.parse_line(line)


def test_parse_good_line():
    e = lr.parse_line(GOOD)
    assert e["ip"] == "10.0.1.12"
    assert e["method"] == "GET"
    assert e["path"] == "/api/events"
    assert e["status"] == 200
    assert e["size"] == 528
    assert (e["time"].hour, e["time"].minute) == (14, 5)
    assert e["time"].utcoffset() == timedelta(hours=-7)


def test_parse_dash_size_is_zero():
    assert lr.parse_line(NO_SIZE)["size"] == 0


@pytest.mark.parametrize(
    "bad", ["", "hello world", GOOD[: len(GOOD) // 2], GOOD.replace("Jan", "Foo")]
)
def test_parse_bad_line_returns_none(bad):
    assert lr.parse_line(bad) is None


def test_read_log_counts_bad_lines(tmp_path):
    log = tmp_path / "access.log"
    log.write_text(f"{GOOD}\n{ERR}\nnot a log line\n\n{NO_SIZE}\n")
    entries, bad = lr.read_log(log)
    assert len(entries) == 3
    assert bad == 1


def test_status_summary():
    entries = [entry(status=s) for s in (200, 201, 304, 404, 404, 500)]
    assert lr.status_summary(entries) == {"2xx": 2, "3xx": 1, "4xx": 2, "5xx": 1}


def test_status_summary_empty():
    assert lr.status_summary([]) == {"2xx": 0, "3xx": 0, "4xx": 0, "5xx": 0}


def test_top_orders_by_count_then_value():
    entries = [entry(path=p) for p in ["/b", "/a", "/b", "/c", "/a", "/b"]]
    assert lr.top(entries, "path", 2) == [("/b", 3), ("/a", 2)]
    assert lr.top(entries, "path") == [("/b", 3), ("/a", 2), ("/c", 1)]


def test_error_rate():
    entries = [entry(status=s) for s in (200, 200, 500, 503, 404, 200, 200, 200)]
    assert lr.error_rate(entries) == 0.25
    assert lr.error_rate([]) == 0.0


def test_busiest_hour():
    entries = [entry(hour=h) for h in (9, 14, 14, 9, 14, 23)]
    assert lr.busiest_hour(entries) == 14
    assert lr.busiest_hour([]) is None


def test_report_on_the_real_log(capsys):
    lr.main([str(Path(__file__).parent / "logs" / "access.log")])
    out = capsys.readouterr().out
    assert "Requests: 1800 (3 malformed lines skipped)" in out
    assert "Busiest hour: 14:00" in out
