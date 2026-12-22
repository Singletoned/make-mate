"""Choose the version to release, write it to the project files, and print it.

Usage: set_release_version.py LATEST_TAG (an empty string before the first release)

A committed version newer than the latest tag is released as it is, which is how
to make a minor or major release. Otherwise the next patch version is released.
"""

import re
import sys
import tomllib
from pathlib import Path

VERSION_FILES = [(Path("Cargo.toml"), "package"), (Path("pyproject.toml"), "project")]
VERSION_PATTERN = r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)"


def parse(version):
    match = re.fullmatch(VERSION_PATTERN, version)
    if match is None:
        raise SystemExit(f"release: expected a version like X.Y.Z, found {version!r}")
    return tuple(map(int, match.groups()))


def committed_version():
    versions = {
        tomllib.loads(path.read_text())[section]["version"] for path, section in VERSION_FILES
    }
    if len(versions) != 1:
        raise SystemExit("release: Cargo and Python versions differ; reconcile them first")
    return versions.pop()


def choose_version(current, latest_tag):
    committed = parse(current)
    if not latest_tag:
        return current
    released = parse(latest_tag.removeprefix("v"))
    if committed < released:
        raise SystemExit(f"release: committed version {current} is older than {latest_tag}")
    if committed > released:
        return current
    major, minor, patch = released
    return f"{major}.{minor}.{patch + 1}"


def write_version(version):
    for path, section in VERSION_FILES:
        text = path.read_text()
        start = text.index(f"[{section}]\n")
        end = text.find("\n[", start + 1)
        if end == -1:
            end = len(text)
        updated, count = re.subn(
            r'^version\s*=\s*"[^"\n]+"$', f'version = "{version}"', text[start:end], flags=re.M
        )
        if count != 1:
            raise SystemExit(f"release: expected one version line in {path} [{section}]")
        path.write_text(text[:start] + updated + text[end:])


def main():
    current = committed_version()
    version = choose_version(current, sys.argv[1])
    if version != current:
        write_version(version)
    print(version)


if __name__ == "__main__":
    main()
