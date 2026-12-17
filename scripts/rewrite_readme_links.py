#!/usr/bin/env python3
"""Rewrite relative Markdown links in README.md to absolute GitHub URLs for PyPI."""

from __future__ import annotations

import argparse
import re
import zipfile
from pathlib import Path

INLINE_LINK_RE = re.compile(
    r"(?P<bang>!?)"
    r"\[(?P<label>(?:[^\[\]]|\[[^\]]*\])*)\]"
    r"\((?P<target>[^)\s]+)(?P<title>(?:\s+\"[^\"]*\")?)\)"
)
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
SCHEME_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")


def is_relative_target(target: str) -> bool:
    if not target or target.startswith(("#", "//")):
        return False
    return not SCHEME_RE.match(target)


def rewrite_target(
    target: str,
    *,
    is_image: bool,
    repo: str,
    ref: str,
    root: Path | None,
) -> str:
    if not is_relative_target(target):
        return target

    path_part, sep, fragment = target.partition("#")
    normalized = path_part
    while normalized.startswith("./"):
        normalized = normalized[2:]
    if root is not None and not (root / normalized).exists():
        raise FileNotFoundError(f"Relative README link target does not exist: {target}")

    if is_image:
        url = f"https://raw.githubusercontent.com/{repo}/{ref}/{normalized}"
    else:
        url = f"https://github.com/{repo}/blob/{ref}/{normalized}"
    return f"{url}{sep}{fragment}" if sep else url


def rewrite_markdown(text: str, *, repo: str, ref: str, root: Path | None) -> str:
    lines: list[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0

    for line in text.splitlines(keepends=True):
        fence_match = FENCE_RE.match(line)
        if fence_match:
            marker = fence_match.group(1)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len:
                in_fence = False
            lines.append(line)
            continue

        if in_fence:
            lines.append(line)
            continue

        def replace(match: re.Match[str]) -> str:
            bang = match.group("bang")
            label = match.group("label")
            target = match.group("target")
            title = match.group("title")
            new_target = rewrite_target(
                target,
                is_image=bool(bang),
                repo=repo,
                ref=ref,
                root=root,
            )
            return f"{bang}[{label}]({new_target}{title})"

        lines.append(INLINE_LINK_RE.sub(replace, line))

    return "".join(lines)


def find_relative_links(text: str) -> list[str]:
    found: list[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0

    for line in text.splitlines():
        fence_match = FENCE_RE.match(line)
        if fence_match:
            marker = fence_match.group(1)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len:
                in_fence = False
            continue
        if in_fence:
            continue
        for match in INLINE_LINK_RE.finditer(line):
            target = match.group("target")
            if is_relative_target(target):
                found.append(target)
    return found


def verify_wheel(wheel_path: Path) -> None:
    with zipfile.ZipFile(wheel_path) as zf:
        metadata_names = [n for n in zf.namelist() if n.endswith(".dist-info/METADATA")]
        if len(metadata_names) != 1:
            raise ValueError(
                f"Expected 1 METADATA file in {wheel_path}, found {metadata_names}"
            )
        metadata = zf.read(metadata_names[0]).decode("utf-8")

    _, sep, body = metadata.partition("\n\n")
    if not sep:
        raise ValueError(f"Wheel {wheel_path} METADATA has no README body")

    relative = find_relative_links(body)
    if relative:
        raise ValueError(
            f"Wheel {wheel_path} README still contains relative links: {relative}"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    rewrite_cmd = subparsers.add_parser("rewrite", help="Rewrite links in a Markdown file")
    rewrite_cmd.add_argument("readme", type=Path)
    rewrite_cmd.add_argument("--repo", required=True, help="GitHub owner/repo")
    rewrite_cmd.add_argument("--ref", required=True, help="Git ref (tag or branch)")

    verify_cmd = subparsers.add_parser(
        "verify-wheel", help="Fail if a wheel's METADATA README has relative links"
    )
    verify_cmd.add_argument("wheels", type=Path, nargs="+")

    args = parser.parse_args()
    if args.command == "rewrite":
        original = args.readme.read_text(encoding="utf-8")
        rewritten = rewrite_markdown(
            original,
            repo=args.repo,
            ref=args.ref,
            root=args.readme.parent,
        )
        args.readme.write_text(rewritten, encoding="utf-8")
    elif args.command == "verify-wheel":
        for wheel in args.wheels:
            verify_wheel(wheel)


if __name__ == "__main__":
    main()
