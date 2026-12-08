"""Tests for smoke_test.sh. Each test starts a real copy of the app on a free port."""

import shutil
import subprocess
import threading
from pathlib import Path

import pytest
from flask import Flask
from werkzeug.serving import make_server

from app import create_app

SCRIPT = Path(__file__).parent / "smoke_test.sh"


def serve(app):
    server = make_server("127.0.0.1", 0, app)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, f"http://127.0.0.1:{server.server_port}"


@pytest.fixture
def good_url(tmp_path):
    server, url = serve(create_app(str(tmp_path / "smoke.db")))
    yield url
    server.shutdown()


@pytest.fixture
def unhealthy_url():
    app = Flask("unhealthy")

    @app.get("/health")
    def health():
        return {"status": "starting"}, 503

    server, url = serve(app)
    yield url
    server.shutdown()


@pytest.fixture
def broken_api_url(tmp_path):
    app = create_app(str(tmp_path / "broken.db"))
    app.view_functions["add_event"] = lambda: ({"error": "database is locked"}, 500)
    server, url = serve(app)
    yield url
    server.shutdown()


def run(*args):
    return subprocess.run(
        ["bash", str(SCRIPT), *args], capture_output=True, text=True, timeout=60, check=False
    )


def test_usage_without_url():
    result = run()
    assert result.returncode == 1
    assert "Usage" in result.stderr


def test_passes_against_a_working_server(good_url):
    result = run(good_url)
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.count("PASS") == 4
    assert "All smoke tests passed." in result.stdout


def test_trailing_slash_is_fine(good_url):
    assert run(good_url + "/").returncode == 0


def test_fails_when_unhealthy(unhealthy_url):
    result = run(unhealthy_url)
    assert result.returncode == 1
    assert "FAIL" in result.stderr


def test_fails_when_events_cannot_be_added(broken_api_url):
    result = run(broken_api_url)
    assert result.returncode == 1
    assert "FAIL" in result.stderr
    assert "All smoke tests passed." not in result.stdout


def test_fails_when_nothing_is_listening():
    result = run("http://127.0.0.1:9")
    assert result.returncode == 1


def test_smoke_script_is_shellcheck_clean():
    if shutil.which("shellcheck") is None:
        pytest.skip(
            "shellcheck is not installed; run: python -m pip install -r requirements-dev.txt"
        )
    result = subprocess.run(
        ["shellcheck", str(SCRIPT)], capture_output=True, text=True, check=False
    )
    assert result.returncode == 0, result.stdout
