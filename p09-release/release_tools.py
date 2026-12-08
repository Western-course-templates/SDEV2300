"""Helpers for the release workflow: versions, tags, and release notes.

Complete parse_tag, bump, and notes_for. The tests in test_release_tools.py describe them.

Usage:
    python release_tools.py notes TAG          print the release notes for a tag such as p09-v1.2.0
    python release_tools.py bump VERSION PART  print the next version (PART: major, minor, or patch)
"""

import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
TAG = re.compile(r"^p09-v(\d+)\.(\d+)\.(\d+)$")
VERSION = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")
APP_VERSION = re.compile(r'^VERSION = "([^"]+)"$', re.M)


def parse_tag(tag):
    """Return the version in a release tag: 'p09-v1.2.0' gives '1.2.0'.

    Raises ValueError if the tag is not p09-vMAJOR.MINOR.PATCH.
    """
    # TODO: write parse_tag
    raise NotImplementedError


def bump(version, part):
    """Return the next version after version, bumping the major, minor, or patch number."""
    # TODO: write bump
    raise NotImplementedError


def notes_for(changelog, version):
    """Return the changelog text under the heading for version, without the heading itself.

    Raises ValueError if there is no section for version, or if it is empty.
    """
    # TODO: write notes_for
    raise NotImplementedError


def app_version(source):
    """Return the VERSION string set in the app's source code."""
    match = APP_VERSION.search(source)
    if not match:
        raise ValueError("app.py does not set VERSION")
    return match.group(1)


def main(argv):
    """Run a command; return the exit status."""
    try:
        if len(argv) == 2 and argv[0] == "notes":
            version = parse_tag(argv[1])
            in_app = app_version((HERE / "app.py").read_text())
            if in_app != version:
                raise ValueError(f"the tag says {version}, but app.py says VERSION = {in_app!r}")
            print(notes_for((HERE / "CHANGELOG.md").read_text(), version))
            return 0
        if len(argv) == 3 and argv[0] == "bump":
            print(bump(argv[1], argv[2]))
            return 0
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    print(__doc__.strip(), file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
