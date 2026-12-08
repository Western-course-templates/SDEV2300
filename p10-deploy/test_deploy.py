"""Tests for deploy.sh.

These tests put fake docker and curl commands first on the PATH. The fake docker remembers
which image is "running", and the fake curl reports it healthy unless the image name
contains "broken". So the tests check deploy.sh's decisions without needing Docker.
"""

import os
import shutil
import subprocess
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parent / "deploy.sh"

FAKE_DOCKER = """#!/usr/bin/env bash
echo "docker $*" >> "$FAKE_DIR/calls.txt"
state="$FAKE_DIR/running"
case "$1" in
    pull) [[ "$2" != *missing* ]] ;;
    inspect) [[ -f "$state" ]] && cat "$state" ;;
    rm) rm -f "$state" ;;
    run) echo "${@: -1}" > "$state"; echo "fakecontainerid" ;;
    logs) echo "Traceback: the app crashed" ;;
    *) exit 0 ;;
esac
"""

FAKE_CURL = """#!/usr/bin/env bash
echo "curl $*" >> "$FAKE_DIR/calls.txt"
state="$FAKE_DIR/running"
[[ -f "$state" ]] && ! grep -q broken "$state"
"""


@pytest.fixture
def fake(tmp_path):
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    for name, text in (("docker", FAKE_DOCKER), ("curl", FAKE_CURL)):
        (bin_dir / name).write_text(text)
        (bin_dir / name).chmod(0o755)
    return tmp_path


def deploy(fake, image=None, running=None, **settings):
    if running:
        (fake / "running").write_text(running + "\n")
    env = {
        **os.environ,
        "PATH": f"{fake / 'bin'}:{os.environ['PATH']}",
        "FAKE_DIR": str(fake),
        "HEALTH_RETRIES": "3",
        "HEALTH_DELAY": "0",
        "DEPLOY_LOG": str(fake / "deploy.log"),
        **settings,
    }
    args = ["bash", str(SCRIPT)] + ([image] if image else [])
    return subprocess.run(args, capture_output=True, text=True, env=env, timeout=60, check=False)


def calls(fake):
    path = fake / "calls.txt"
    return path.read_text().splitlines() if path.exists() else []


def running(fake):
    path = fake / "running"
    return path.read_text().strip() if path.exists() else None


def test_usage_without_image(fake):
    result = deploy(fake)
    assert result.returncode == 2
    assert "Usage" in result.stderr


def test_first_deploy(fake):
    result = deploy(fake, "events:1.0.0")
    assert result.returncode == 0, result.stdout + result.stderr
    assert running(fake) == "events:1.0.0"
    assert "docker pull events:1.0.0" in calls(fake)
    run_call = next(c for c in calls(fake) if c.startswith("docker run"))
    assert "--name mustang-staging" in run_call
    assert "-p 8080:8000" in run_call
    assert "-v mustang-data:/data" in run_call, (
        "mount the data volume so the database survives deploys"
    )
    assert "Deployed events:1.0.0." in result.stdout


def test_replaces_the_previous_version(fake):
    result = deploy(fake, "events:1.1.0", running="events:1.0.0")
    assert result.returncode == 0
    assert "docker rm -f mustang-staging" in calls(fake)
    assert running(fake) == "events:1.1.0"


def test_rolls_back_an_unhealthy_release(fake):
    result = deploy(fake, "events:broken", running="events:1.0.0")
    assert result.returncode == 1
    assert running(fake) == "events:1.0.0", "the previous version should be running again"
    assert "Rolled back to events:1.0.0." in result.stdout
    assert "Traceback: the app crashed" in (fake / "deploy.log").read_text()


def test_unhealthy_with_nothing_to_roll_back_to(fake):
    result = deploy(fake, "events:broken")
    assert result.returncode == 1
    assert running(fake) is None, "the unhealthy container should be removed"


def test_health_checks_are_retried(fake):
    deploy(fake, "events:broken")
    health_calls = [c for c in calls(fake) if c.startswith("curl")]
    assert len(health_calls) == 3
    assert all("http://localhost:8080/health" in c for c in health_calls)


def test_failed_pull_changes_nothing(fake):
    result = deploy(fake, "events:missing", running="events:1.0.0")
    assert result.returncode == 1
    assert running(fake) == "events:1.0.0"
    assert not any(c.startswith(("docker rm", "docker run")) for c in calls(fake))


def test_skip_pull(fake):
    assert deploy(fake, "events:1.0.0", SKIP_PULL="1").returncode == 0
    assert not any(c.startswith("docker pull") for c in calls(fake))


def test_custom_name_port_and_env_file(fake):
    result = deploy(
        fake, "events:1.0.0", CONTAINER_NAME="blue", HOST_PORT="9000", ENV_FILE="prod.env"
    )
    assert result.returncode == 0
    run_call = next(c for c in calls(fake) if c.startswith("docker run"))
    assert "--name blue" in run_call
    assert "-p 9000:8000" in run_call
    assert "--env-file prod.env" in run_call
    assert any("localhost:9000/health" in c for c in calls(fake))


def test_no_env_file_by_default(fake):
    deploy(fake, "events:1.0.0")
    run_call = next(c for c in calls(fake) if c.startswith("docker run"))
    assert "--env-file" not in run_call


def test_log_file_has_timestamps(fake):
    deploy(fake, "events:1.0.0")
    lines = (fake / "deploy.log").read_text().splitlines()
    assert lines, "deploy.sh should write to DEPLOY_LOG"
    assert all(line[:4].isdigit() and "T" in line.split()[0] for line in lines)


def test_deploy_script_is_shellcheck_clean():
    if shutil.which("shellcheck") is None:
        pytest.skip(
            "shellcheck is not installed; run: python -m pip install -r requirements-dev.txt"
        )
    result = subprocess.run(
        ["shellcheck", str(SCRIPT)], capture_output=True, text=True, check=False
    )
    assert result.returncode == 0, result.stdout
