"""Tests for backup.sh. Each test runs the script in a temporary folder."""

import re
import shutil
import subprocess
import tarfile
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parent / "backup.sh"
NAME_PATTERN = re.compile(r"^backup-site-\d{8}-\d{6}\.tar\.gz$")


def run(*args):
    return subprocess.run(["bash", str(SCRIPT), *args], capture_output=True, text=True, check=False)


@pytest.fixture
def site(tmp_path):
    src = tmp_path / "site"
    (src / "css").mkdir(parents=True)
    (src / "index.html").write_text("<h1>Hello</h1>")
    (src / "css" / "style.css").write_text("body { color: black; }")
    return src


def backups(folder):
    return sorted(p.name for p in folder.glob("backup-site-*.tar.gz"))


def test_creates_named_archive(site, tmp_path):
    dest = tmp_path / "backups"
    result = run(str(site), str(dest))
    assert result.returncode == 0, result.stderr
    names = backups(dest)
    assert len(names) == 1 and NAME_PATTERN.match(names[0])
    assert f"Created {dest / names[0]}" in result.stdout


def test_archive_contains_the_folder(site, tmp_path):
    dest = tmp_path / "backups"
    run(str(site), str(dest))
    with tarfile.open(dest / backups(dest)[0]) as tar:
        members = set(tar.getnames())
    assert {"site/index.html", "site/css/style.css"} <= members


def test_creates_missing_destination(site, tmp_path):
    dest = tmp_path / "a" / "b"
    assert run(str(site), str(dest)).returncode == 0
    assert len(backups(dest)) == 1


def test_keeps_only_newest(site, tmp_path):
    dest = tmp_path / "backups"
    dest.mkdir()
    old = [f"backup-site-2020010{d}-120000.tar.gz" for d in range(1, 5)]
    for name in old:
        (dest / name).write_text("old")
    (dest / "backup-other-20200101-120000.tar.gz").write_text("another folder")
    result = run("-k", "2", str(site), str(dest))
    assert result.returncode == 0, result.stderr
    names = backups(dest)
    assert len(names) == 2
    assert names[0] == old[-1]
    assert (dest / "backup-other-20200101-120000.tar.gz").exists(), (
        "only delete this folder's backups"
    )
    assert result.stdout.count("Removed ") == 3


def test_default_keep_is_five(site, tmp_path):
    dest = tmp_path / "backups"
    dest.mkdir()
    for d in range(1, 8):
        (dest / f"backup-site-2020010{d}-120000.tar.gz").write_text("old")
    assert run(str(site), str(dest)).returncode == 0
    assert len(backups(dest)) == 5


@pytest.mark.parametrize("args", [[], ["only-one"], ["a", "b", "c"]])
def test_wrong_argument_count(args):
    result = run(*args)
    assert result.returncode == 1
    assert "Usage" in result.stderr


@pytest.mark.parametrize("keep", ["0", "-3", "two"])
def test_bad_keep_value(site, tmp_path, keep):
    result = run("-k", keep, str(site), str(tmp_path / "backups"))
    assert result.returncode == 1


def test_unknown_option(site, tmp_path):
    result = run("-x", str(site), str(tmp_path / "backups"))
    assert result.returncode == 1
    assert "Usage" in result.stderr


def test_missing_source(tmp_path):
    result = run(str(tmp_path / "nope"), str(tmp_path / "backups"))
    assert result.returncode == 2
    assert result.stderr.strip(), "explain the error on standard error"
    assert not (tmp_path / "backups").exists() or not backups(tmp_path / "backups")


def test_trailing_slash_is_fine(site, tmp_path):
    dest = tmp_path / "backups"
    assert run(str(site) + "/", str(dest) + "/").returncode == 0
    assert len(backups(dest)) == 1


def test_shellcheck_is_clean():
    if shutil.which("shellcheck") is None:
        pytest.skip(
            "shellcheck is not installed; run: python -m pip install -r requirements-dev.txt"
        )
    result = subprocess.run(
        ["shellcheck", str(SCRIPT)], capture_output=True, text=True, check=False
    )
    assert result.returncode == 0, result.stdout
