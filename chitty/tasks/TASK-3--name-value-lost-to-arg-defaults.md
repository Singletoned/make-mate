---
title: NAME=value lost to arg defaults
status: done
labels:
  - bug
difficulty: low
created: 2026-12-15
moved_from: TASK-SXK6F2
---

## Description

`mate TARGET NAME=value` must reach `make` with `NAME=value`, even when `NAME` is a declared argument with a default.

Cause: `build_invocation` in `src/lib.rs` keeps explicit `NAME=value` words in `variables`, then walks the `# args:` declarations and appends `NAME=<default>` for every declared argument without a positional value. Make uses the last command-line assignment, so the default wins. With `# args: client since?= run?=`, `mate share acme RUN=x` runs make with `RUN=x ... RUN=`, so `RUN` is empty. In one project this shared every document for a client instead of one run. Plain `make share CLIENT=acme RUN=x` works.

Fix: when the caller passed an explicit assignment for a declared argument's make variable name (`make_variable_name`), do not append its default. An explicit assignment also satisfies a required argument, so `mate release VERSION=1.2.3` must not fail with a missing argument error. Positional values still map to declarations by index, as today. Keep `build_invocation` a pure function and test it directly. The name is the text before the first `=` in the word. Add one sentence to `README.md` after the `mate greet` / `make greet` example, saying a named assignment overrides a declared argument.

Property tests: add `proptest` as a dev-dependency. It is not in `Cargo.toml` yet.

Out of scope: matching lowercase or dashed spellings (`run=x` for `RUN`), rejecting undeclared `NAME=value` words (make honours them), and passing a value both positionally and as `NAME=value`.

## Acceptance Criteria

- [ ] A `proptest` test in the `tests` module of `src/lib.rs` passes. It generates a target with declared arguments (names unique after `make_variable_name` and free of `=`, `?` and whitespace), chooses one declared argument, makes every declaration after it optional or defaulted, passes positional values (free of `=`) for exactly the declarations before it, then `NAME=value` for the chosen one. Property: `build_invocation` succeeds and the last assignment to `NAME` in `variables` is `NAME=value`.
- [ ] A unit test in `src/lib.rs` shows `build_invocation` accepts a required argument given only as `NAME=value` and does not return `MateError::MissingArgument`.
- [ ] A new fixture `tests/fixtures/named-args/Makefile` has a target with `# args: client run?=` whose recipe prints `run=$(RUN)`. A test in `tests/completion_contract.rs` runs `mate -f <fixture> <target> acme RUN=abc` and the output contains `run=abc`. Regression tests: every existing test in `tests/completion_contract.rs` and `src/lib.rs`.

## Plan

Add direct property and required-argument tests plus an end-to-end fixture, verify they fail before the fix, then preserve explicit assignments when resolving declarations. Document the behavior and run project checks.

## Notes

### 2026-12-15T13:19:45Z brisk-quartz-jay

Before the fix, the property failed on required A= with MissingArgument, the required VERSION test failed with MissingArgument, and the integration fixture printed run= instead of run=abc.

### 2026-12-15T13:21:57Z vivid-silver-adder

Reviewed: Named assignments satisfy declarations without replacing their values; make check and cargo test pass.
1: pass - cargo test named_assignment_overrides_declared_argument passes; with build_invocation restored to main, it fails with MissingArgument for A=.
2: pass - cargo test accepts_named_required_argument passes; with build_invocation restored to main, it fails with MissingArgument for VERSION=1.2.3.
3: pass - cargo test passes the fixture and existing unit and completion tests; with build_invocation restored to main, cargo test named_assignment_overrides_default_in_make fails with stdout run= instead of run=abc.

## Summary

Named make assignments now satisfy required declarations and override defaults. Added property, unit and end-to-end coverage; cargo test and make check pass.

## History

- 2026-12-15T11:16:16Z zesty-dusky-yellowhammer → backlog
- 2026-12-15T11:16:16Z zesty-dusky-yellowhammer: changed notes
- 2026-12-15T11:17:11Z zesty-dusky-yellowhammer: replaced notes; changed title, labels, difficulty, description, acceptance criteria
- 2026-12-15T11:17:16Z zesty-dusky-yellowhammer backlog → planning
- 2026-12-15T11:17:16Z zesty-dusky-yellowhammer planning → cold-read
- 2026-12-15T11:19:11Z zesty-dusky-yellowhammer: changed description, acceptance criteria
- 2026-12-15T11:20:12Z zesty-dusky-yellowhammer: changed description, acceptance criteria
- 2026-12-15T11:20:12Z zesty-dusky-yellowhammer cold-read → todo
- 2026-12-15T11:20:16Z zesty-dusky-yellowhammer: renumbered from TASK-SXK6F2
- 2026-12-15T13:18:53Z brisk-quartz-jay todo → doing
- 2026-12-15T13:18:54Z brisk-quartz-jay: ran work with agent_command
- 2026-12-15T13:19:04Z brisk-quartz-jay: wrote the plan
- 2026-12-15T13:19:45Z brisk-quartz-jay: changed notes
- 2026-12-15T13:20:11Z brisk-quartz-jay: changed summary
- 2026-12-15T13:20:12Z brisk-quartz-jay: changed owner
- 2026-12-15T13:20:12Z brisk-quartz-jay doing → review
- 2026-12-15T13:21:19Z vivid-silver-adder: ran review with agent_command
- 2026-12-15T13:21:57Z vivid-silver-adder: changed notes
- 2026-12-15T13:21:57Z vivid-silver-adder review → done
