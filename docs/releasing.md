# Releasing make-mate

[GitHub CI](../.github/workflows/ci.yml) runs Rust checks and builds and installs release wheels on Linux x86-64 (glibc 2.28+) and Apple Silicon macOS. Pushes to `main` and pull requests do not publish anything.

## Publishing setup

This is already set up for make-mate. Repeat it only if the GitHub environment or the PyPI publisher is lost.

1. In GitHub, create an Actions environment named `pypi`. Restrict deployments to release tags (`v*`) and require a reviewer if available.
2. In the `make-mate` project's publishing settings on PyPI, add a [Trusted Publisher](https://docs.pypi.org/trusted-publishers/adding-a-publisher/) with owner `Singletoned`, repository `make-mate`, workflow `release.yml` and environment `pypi`. No PyPI API token is needed.

## Cut a release

Install Python 3.11+, [uv](https://docs.astral.sh/uv/), [the GitHub CLI](https://cli.github.com/), and the Pi coding assistant (`pi`). Authenticate with `gh auth login` and configure Pi with a working model.

From `main`, run:

```sh
mate release
# Or, without mate:
make release
```

The command normally releases the next patch version after the latest release tag. For a minor or major release, first commit the new version in `Cargo.toml`, `Cargo.lock`, and `pyproject.toml`: a committed version newer than the latest tag is released as it is. If `main` has no commits since the latest tag, the command stops.

It prepares the release from committed `main` in a temporary worktree, committing the version change if one is needed. After local checks pass, Pi drafts the release notes from the README and the commits since the previous release tag (or the full history for the first release). Review or edit the draft in Git's tag editor. To cancel, exit the editor with an error. The command pushes `main` and the annotated tag atomically, waits for the matching GitHub Actions run, then installs the published version locally with `uv tool install`. If Pi fails or returns no notes, nothing is tagged or pushed.

[`release.yml`](../.github/workflows/release.yml) rebuilds and tests both wheels, publishes them to PyPI, and creates a GitHub release with the same wheels and tag notes. If publishing succeeds but the GitHub release step fails, don't rerun the PyPI job. If the tagged workflow itself needs a fix, rerunning it still uses the original revision: download the wheels from that run and create the GitHub release from the existing tag instead. Don't move a published tag or try to replace a published wheel; cut a new version if you need to change the artifacts.

Verify `uv tool install make-mate` in a clean environment on the supported platforms.
