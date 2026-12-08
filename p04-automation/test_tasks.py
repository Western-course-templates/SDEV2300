"""Tests for tasks.sh and the pre-commit hook.

Each test copies tasks.sh into a small scratch project, so running the tests never
runs this project's own test suite from inside itself.
"""

import os
import shutil
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).parent
COMMANDS = ["help", "install", "lint", "format", "test", "check", "run", "clean"]
CLEAN_CODE = (
    '"""A tidy module."""\n\n\ndef add(a, b):\n    """Return a plus b."""\n    return a + b\n'
)
PASSING_TEST = (
    '"""A test that passes."""\n\nfrom good import add\n\n\n'
    "def test_add():\n    assert add(2, 3) == 5\n"
)


@pytest.fixture
def project(tmp_path):
    proj = tmp_path / "proj"
    proj.mkdir()
    shutil.copy(HERE / "tasks.sh", proj / "tasks.sh")
    (proj / "ruff.toml").write_text('line-length = 100\n[lint]\nselect = ["E", "W", "F"]\n')
    (proj / "good.py").write_text(CLEAN_CODE)
    (proj / "test_good.py").write_text(PASSING_TEST)
    return proj


def run(project, *args):
    # Run from a different folder on purpose: tasks.sh must find its own folder.
    return subprocess.run(
        ["bash", str(project / "tasks.sh"), *args],
        cwd=project.parent,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )


def test_help_lists_every_command(project):
    result = run(project, "help")
    assert result.returncode == 0
    for name in COMMANDS:
        assert name in result.stdout, f"help does not mention '{name}'"


def test_no_command_shows_help(project):
    result = run(project)
    assert result.returncode == 0
    assert "Usage" in result.stdout


def test_unknown_command(project):
    result = run(project, "deploy-to-mars")
    assert result.returncode == 1
    assert "Unknown command" in result.stderr


def test_lint_passes_on_clean_code(project):
    assert run(project, "lint").returncode == 0


def test_lint_fails_on_unused_import(project):
    (project / "bad.py").write_text('"""Bad."""\n\nimport os\n')
    assert run(project, "lint").returncode != 0


def test_lint_fails_on_bad_formatting(project):
    (project / "ugly.py").write_text('"""Ugly."""\n\nx = [1,2,   3]\n')
    assert run(project, "lint").returncode != 0


def test_format_fixes_formatting(project):
    (project / "ugly.py").write_text('"""Ugly."""\n\nx = [1,2,   3]\n')
    assert run(project, "format").returncode == 0
    assert (project / "ugly.py").read_text().endswith("x = [1, 2, 3]\n")
    assert run(project, "lint").returncode == 0


def test_test_command_passes(project):
    result = run(project, "test")
    assert result.returncode == 0, result.stdout + result.stderr


def test_test_command_fails_when_a_test_fails(project):
    (project / "test_bad.py").write_text('"""Fails."""\n\n\ndef test_bad():\n    assert 1 == 2\n')
    assert run(project, "test").returncode != 0


def test_check_passes(project):
    result = run(project, "check")
    assert result.returncode == 0, result.stdout + result.stderr
    assert "All checks passed" in result.stdout


def test_check_stops_after_lint_failure(project):
    (project / "bad.py").write_text('"""Bad."""\n\nimport os\n')
    marker = project / "tests_ran.txt"
    (project / "test_marker.py").write_text(
        f'"""Marker."""\n\nfrom pathlib import Path\n\n\ndef test_marker():\n'
        f'    Path(r"{marker}").write_text("yes")\n'
    )
    assert run(project, "check").returncode != 0
    assert not marker.exists(), "check should stop before running the tests when lint fails"


def test_clean_removes_caches_and_databases(project):
    for folder in ["__pycache__", "sub/__pycache__", ".pytest_cache", ".ruff_cache"]:
        (project / folder).mkdir(parents=True, exist_ok=True)
        (project / folder / "junk").write_text("junk")
    (project / "events.db").write_text("data")
    result = run(project, "clean")
    assert result.returncode == 0
    for folder in ["__pycache__", "sub/__pycache__", ".pytest_cache", ".ruff_cache"]:
        assert not (project / folder).exists(), f"{folder} was not removed"
    assert not (project / "events.db").exists()
    assert (project / "good.py").exists(), "clean must not delete source code"


def test_tasks_script_is_shellcheck_clean():
    if shutil.which("shellcheck") is None:
        pytest.skip(
            "shellcheck is not installed; run: python -m pip install -r requirements-dev.txt"
        )
    result = subprocess.run(
        ["shellcheck", str(HERE / "tasks.sh")], capture_output=True, text=True, check=False
    )
    assert result.returncode == 0, result.stdout


def test_pre_commit_hook():
    hook = HERE / "hooks" / "pre-commit"
    assert hook.exists(), "Create hooks/pre-commit"
    assert os.access(hook, os.X_OK), "hooks/pre-commit must be executable"
    assert "tasks.sh" in hook.read_text(), "the hook should run tasks.sh"
