---
title: Rename Makefile targets to naming palette
status: done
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

## Plan

Rename and consolidate the Makefile targets, update release and development callers, then verify the target list, default dry run, full checks, and a version bump in a disposable worktree.

## Notes

### 2026-12-15T13:27:30Z open-silver-stoat

The existing taidy recipe fails on Rust 2024 let chains because its rustfmt invocation uses an older edition; it also rewrote unrelated files. Restored those formatter changes; cargo fmt itself succeeds.

### 2026-12-15T13:29:41Z sunny-ginger-toad

Reviewed: Target rename and release workflow meet the criteria.
1: pass - `mate --list` lists exactly the 11 requested targets with descriptions.
2: pass - `make check` succeeds; `make -n` prints clippy, test and all six requested smoke commands.
3: pass - In a detached worktree, bumped both manifests from 0.1.15 to 0.1.16 without editing Cargo.lock; `cargo check && make check` succeeded. Worktree removed.
4: pass - The specified `rg` command returned no matches.

## Summary

Renamed and consolidated Makefile targets and updated development and release callers. Verified target listing, default dry run, make check, stale references, and an isolated version bump followed by cargo check and make check. Existing taidy recipe fails on Rust 2024 let chains; reported separately.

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
- 2026-12-15T13:26:55Z open-silver-stoat todo → doing
- 2026-12-15T13:26:56Z open-silver-stoat: ran work with agent_command
- 2026-12-15T13:27:09Z open-silver-stoat: wrote the plan
- 2026-12-15T13:27:30Z open-silver-stoat: changed notes
- 2026-12-15T13:27:53Z open-silver-stoat: changed summary
- 2026-12-15T13:27:55Z open-silver-stoat: changed owner
- 2026-12-15T13:27:55Z open-silver-stoat doing → review
- 2026-12-15T13:29:01Z sunny-ginger-toad: ran review with agent_command
- 2026-12-15T13:29:41Z sunny-ginger-toad: changed notes
- 2026-12-15T13:29:41Z sunny-ginger-toad review → done
