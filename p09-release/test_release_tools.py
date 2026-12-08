"""Tests for release_tools.py."""

from pathlib import Path

import pytest

import release_tools as rt

CHANGELOG = """# Changelog

## [Unreleased]

## [1.2.0] - 2027-04-12

### Added

- Release automation.

## [1.1.0] - 2027-03-29

### Added

- Settings from environment variables.

## [1.0.0] - 2027-02-15

### Added

- The first version.
"""


@pytest.mark.parametrize("tag,version", [("p09-v1.2.0", "1.2.0"), ("p09-v10.0.3", "10.0.3")])
def test_parse_tag(tag, version):
    assert rt.parse_tag(tag) == version


@pytest.mark.parametrize(
    "tag", ["v1.2.0", "p09-v1.2", "p09-1.2.0", "p09-v1.2.0-beta", "p10-v1.2.0", ""]
)
def test_parse_bad_tag(tag):
    with pytest.raises(ValueError):
        rt.parse_tag(tag)


@pytest.mark.parametrize(
    "part,expected", [("patch", "1.4.10"), ("minor", "1.5.0"), ("major", "2.0.0")]
)
def test_bump(part, expected):
    assert rt.bump("1.4.9", part) == expected


def test_bump_bad_input():
    with pytest.raises(ValueError):
        rt.bump("1.4", "patch")
    with pytest.raises(ValueError):
        rt.bump("1.4.9", "huge")


def test_notes_for_middle_section():
    assert rt.notes_for(CHANGELOG, "1.1.0") == "### Added\n\n- Settings from environment variables."


def test_notes_for_last_section():
    assert rt.notes_for(CHANGELOG, "1.0.0") == "### Added\n\n- The first version."


def test_notes_for_does_not_match_a_longer_version():
    assert "Release automation" in rt.notes_for(CHANGELOG, "1.2.0")
    with pytest.raises(ValueError):
        rt.notes_for(CHANGELOG, "1.2")


def test_notes_for_missing_version():
    with pytest.raises(ValueError):
        rt.notes_for(CHANGELOG, "9.9.9")


def test_notes_for_empty_section():
    with pytest.raises(ValueError):
        rt.notes_for("## [2.0.0] - 2027-05-01\n\n## [1.0.0]\n- x\n", "2.0.0")


def test_notes_command_checks_the_app_version(capsys):
    app_version = rt.app_version((Path(__file__).parent / "app.py").read_text())
    assert rt.main(["notes", f"p09-v{app_version}"]) == 0, capsys.readouterr().err
    assert rt.main(["notes", "p09-v99.0.0"]) == 1
    assert "app.py" in capsys.readouterr().err
