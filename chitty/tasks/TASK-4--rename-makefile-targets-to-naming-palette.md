---
title: Rename Makefile targets to naming palette
status: todo
labels:
  - chore
difficulty: low
depends_on:
  - TASK-2
created: 2026-12-15
moved_from: TASK-V3DNZR
---

## Description

make-mate's own `Makefile` must follow the naming rules in `docs/naming.md` (added by TASK-2), since this repo publishes them.

Today it has `help`, `list`, `fmt`, `taidy`, `package`, `install-dev`, `syntax`, `llm`, `version`, `completion` and the `smoke*` family, and its `check` only runs `cargo check`.

Target set after the change (all `.PHONY`, each with a `##` description). Put `check` first so bare `make` runs it:

- `install`: today's `install-dev` (`cargo install --path . --locked --force`).
- `format`: `cargo fmt`, then today's `taidy` recipe.
- `lint`: `cargo fmt --check` and `cargo clippy --locked --all-targets -- -D warnings`.
- `test`, `test-contract`, `test-shells`: unchanged.
- `test-smoke`: one recipe holding today's `version`, `list`, `smoke-completion` and `smoke-args` commands.
- `check`: runs `lint`, `test` and `test-smoke`: everything a change must pass before it lands (`chitty land` runs it).
- `build`: today's `package` (`maturin build`), which makes the wheel that is published.
- `release`, `clean`: unchanged.

Remove `help`, `list`, `syntax`, `llm`, `version`, `completion`, `fmt`, `taidy`, `package`, `install-dev`, `smoke`, `smoke-completion`, `smoke-args`, and the `DEFAULT_SHELL` variable that only `completion` uses. The output of `list`, `syntax`, `llm`, `version` and `completion` is one `cargo run --quiet --bin mate -- <flag>` away.

Update callers: `README.md` "Development" lists only `make check` (drop the `make test`, `make smoke`, `cargo fmt --check` and `cargo clippy` lines, now inside `check`). `scripts/release.sh` runs `make check` then repeats fmt, clippy and test: remove the repeats. Its `make check` currently also refreshes `Cargo.lock` after the version bump; `lint` uses `--locked`, so put an unlocked `cargo check` line (with that comment) just before `make check`. Check `docs/releasing.md` and `AGENTS.md` for target names too.

Property test: none. This is a fixed list of targets and a shell script, checked below.

Out of scope: CI workflow steps in `.github/workflows/`, which call `cargo` directly.

## Acceptance Criteria

- [ ] `mate --list` in the repo root lists exactly `build`, `check`, `clean`, `format`, `install`, `lint`, `release`, `test`, `test-contract`, `test-shells`, `test-smoke`, each with a description.
- [ ] `make check` passes, and `make -n` (bare) prints `cargo clippy`, `cargo test`, and the smoke commands `mate -- --version`, `mate -- --list`, the three `--complete` calls and `release 1.2.3` from today's `smoke*` recipes, showing `check` is the default and covers `lint`, `test` and `test-smoke`.
- [ ] In a throwaway `git worktree`, bump `version` in `Cargo.toml` and `pyproject.toml` without touching `Cargo.lock`, then run the lines of `scripts/release.sh` from the unlocked `cargo check` through `make check`: they pass. Do not tag or push.
- [ ] `rg -n '(make|mate) (help|list|syntax|llm|version|completion|fmt|taidy|package|install-dev|smoke)\b' Makefile README.md AGENTS.md docs scripts` finds nothing.

## History

- 2026-12-15T11:24:49Z zesty-dusky-yellowhammer → planning
- 2026-12-15T11:24:56Z zesty-dusky-yellowhammer planning → cold-read
- 2026-12-15T11:25:26Z zesty-dusky-yellowhammer: cold read
- 2026-12-15T11:25:26Z zesty-dusky-yellowhammer cold-read → planning
- 2026-12-15T11:25:36Z zesty-dusky-yellowhammer: changed description, acceptance criteria
- 2026-12-15T11:25:36Z zesty-dusky-yellowhammer planning → cold-read
- 2026-12-15T11:26:06Z zesty-dusky-yellowhammer: cold read
- 2026-12-15T11:26:06Z zesty-dusky-yellowhammer cold-read → planning
- 2026-12-15T11:26:15Z zesty-dusky-yellowhammer: changed description, acceptance criteria
- 2026-12-15T11:26:16Z zesty-dusky-yellowhammer planning → cold-read
- 2026-12-15T11:26:36Z zesty-dusky-yellowhammer: cold read
- 2026-12-15T11:26:36Z zesty-dusky-yellowhammer cold-read → planning
- 2026-12-15T11:26:44Z zesty-dusky-yellowhammer: changed description, acceptance criteria
- 2026-12-15T11:26:44Z zesty-dusky-yellowhammer planning → cold-read
- 2026-12-15T11:27:03Z zesty-dusky-yellowhammer: cold read
- 2026-12-15T11:27:03Z zesty-dusky-yellowhammer cold-read → planning
- 2026-12-15T11:27:07Z zesty-dusky-yellowhammer planning → todo
- 2026-12-15T11:27:07Z zesty-dusky-yellowhammer: renumbered from TASK-V3DNZR
