---
title: List only public targets in mate --list
status: done
labels:
  - bug
difficulty: low
created: 2026-12-15
moved_from: TASK-B9MZX9
---

## Description

`mate --list` and completion must show only the tasks a person is meant to run, while `mate <target>` can still run any real target.

Today `load_targets` in `src/lib.rs` merges two sources: targets from the make database (`parse_make_database_targets`, which already keeps only `.PHONY` targets when any exist) and every target name that `parse_metadata` finds by reading the Makefile text. The second source ignores `.PHONY`, so these leak into the list:

- Words from `:=` variable lines. `parse_metadata` already skips lines with an `=` before the first `:`, but in `BAZ := 3` or `export UV_PROJECT_ENVIRONMENT := $(CURDIR)/.venv` the `:` comes first, so it lists `BAZ`, `export` and `UV_PROJECT_ENVIRONMENT`. Seen in the chitty Makefile, which also listed `PATH` and `VIRTUAL_ENV`.
- Helper targets that are not in `.PHONY`, although `mate --makefile-syntax` says mate prefers `.PHONY` targets.

Effect: a project cannot keep helper targets (for example a guard that refuses a symlinked `.venv`) without showing them to humans.

Change:

1. `parse_metadata` also skips a line when the text after the first `:` starts with `=` (a `:=` assignment), and lines starting with `export `, `unexport `, `override ` or `define `. This holds with or without `.PHONY`.
2. Add a `public: bool` field to `Target`. `load_targets` sets it: when the make database has `.PHONY` targets, only those are public; without `.PHONY`, every target is; names starting with `_` are never public (the owner asked for this). `parse_make_database_targets` currently throws the `.PHONY` set away when there is none; return both sets so `load_targets` can decide, and update its unit tests in `src/lib.rs` to match. `parse_metadata` sets `public: true`; `load_targets` overwrites it.
3. Listing (`print_targets`) and target-name completion show only public targets. The full map still feeds `build_invocation` and argument completion, so `mate _guard` runs and `mate _guard <TAB>` still completes its arguments.

Docs: say targets starting with `_` are hidden, in `mate --makefile-syntax` (`print_makefile_syntax`), `mate --llm` (`print_llm_guidance`), and `docs/conventions.md` next to the existing `.PHONY` sentence at line 22.

Property test: none. The inputs are a small fixed set of Makefile line shapes, each listed in a test.

Out of scope: lines inside `define` ... `endef` bodies, `::=` (macOS make 3.81 reads it as a double-colon rule), conditionals such as `ifeq (a,b:c)`, and targets from included makefiles.

## Acceptance Criteria

- [x] A unit test in the `tests` module of `src/lib.rs` shows `parse_metadata` on text with `BAZ := 3`, `export FOO := 1`, `override X := 2` and `test: ## run` returns only `test`.
- [x] A new fixture `tests/fixtures/hidden-targets/Makefile` has `.PHONY: test _guard`, `export FOO := 1`, a non-phony `helper:` with a recipe and a phony `_guard:` with a recipe. A test in `tests/completion_contract.rs` shows `mate -f <fixture> --list` lists only `test`, and `mate -f <fixture> --complete -- ""` offers `test` and none of `export`, `FOO`, `helper`, `_guard`.
- [x] `prints_makefile_syntax_guidance` and `prints_llm_guidance` in `tests/completion_contract.rs` assert the output says targets starting with `_` are hidden. Regression tests: a new test in `tests/completion_contract.rs` that `mate -f <fixture> _guard` and `mate -f <fixture> helper` each run their recipe and exit 0; `prefers_phony_targets_over_file_targets`; the tests in `src/lib.rs`.

## Plan

Add failing parser and CLI regression tests, retain all discovered targets while marking public ones from the phony set, filter presentation only, and update guidance. Run formatting and project checks.

## Notes

### 2026-12-15T13:15:11Z quick-ebony-badger

Before the fix, parser test returned assignment words, listing test exposed FOO, export, helper and _guard, and both guidance tests failed on the missing hidden-target sentence.

### 2026-12-15T13:17:44Z quick-silver-falcon

Reviewed: Public filtering, direct invocation, completion and guidance verified; `cargo test` and `make check` pass.
1: pass - Parser unit test passes; on the merge base it failed with BAZ, FOO, X, Y, Z and directive names in addition to test.
2: pass - Fixture and CLI test pass; on the merge base the listing test failed with FOO, _guard, export and helper; `cargo run -- -f <fixture> --complete -- ''` also offered those names.
3: pass - Both guidance tests pass and each failed on the merge base for the missing hidden-target wording. Direct invocation, argument completion, phony preference and library regression tests pass in `cargo test`.

## Summary

Public target listing and name completion now respect phony declarations and hide underscore-prefixed targets; hidden targets remain runnable and complete arguments. Parser ignores assignment and directive lines. Added fixture, regression coverage and guidance. cargo test and make check pass.

## History

- 2026-12-15T11:17:32Z zesty-dusky-yellowhammer → planning
- 2026-12-15T11:17:47Z zesty-dusky-yellowhammer: changed description, acceptance criteria
- 2026-12-15T11:19:02Z zesty-dusky-yellowhammer: changed description, acceptance criteria
- 2026-12-15T11:20:12Z zesty-dusky-yellowhammer: changed description
- 2026-12-15T11:20:12Z zesty-dusky-yellowhammer planning → todo
- 2026-12-15T11:20:16Z zesty-dusky-yellowhammer: renumbered from TASK-B9MZX9
- 2026-12-15T13:14:22Z quick-ebony-badger todo → doing
- 2026-12-15T13:14:23Z quick-ebony-badger: ran work with agent_command
- 2026-12-15T13:14:36Z quick-ebony-badger: wrote the plan
- 2026-12-15T13:15:11Z quick-ebony-badger: changed notes
- 2026-12-15T13:15:53Z quick-ebony-badger: changed summary
- 2026-12-15T13:15:53Z quick-ebony-badger: changed owner
- 2026-12-15T13:15:53Z quick-ebony-badger doing → review
- 2026-12-15T13:16:59Z quick-silver-falcon: ran review with agent_command
- 2026-12-15T13:17:44Z quick-silver-falcon: changed notes; ticked acceptance criteria
- 2026-12-15T13:17:44Z quick-silver-falcon review → done
