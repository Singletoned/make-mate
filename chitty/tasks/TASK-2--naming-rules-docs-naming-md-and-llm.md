---
title: 'Naming rules: docs/naming.md and --llm'
status: done
labels:
  - docs
difficulty: low
created: 2026-12-15
moved_from: TASK-P8W48P
---

## Description

Give agents one short, shared vocabulary for task-runner target names, so commands can be guessed and tab-completed across projects.

Why: agents name targets after nearby code, so most projects grow their own words (`dev`, `run` and `serve` all mean "run it locally"). The owner decided the rules below on 2026-12-15. They apply to every task runner (make, just, npm scripts), not only mate. Agents in projects without mate will never run `mate --llm`, so the rules also need a stable URL. There will be no pointer in the owner's global agent guidance.

Change:

1. Add `docs/naming.md`, the single source for the rules, with a `## Naming targets` heading (not `#`, since it sits inside `--llm` output). It opens by saying the rules apply to any task runner.
2. `print_llm_guidance` in `src/lib.rs` prints the file's text with `print!("{}", include_str!("../docs/naming.md"))` (the existing text is one raw-string `println!`, so print it separately), just before the "Compatibility principle" section, followed by the URL `https://github.com/Singletoned/make-mate/blob/main/docs/naming.md`.
3. Add `docs/naming.md` to the file list of the `taidy` target in `Makefile`. Link `docs/naming.md` from the `README.md` sentence that mentions `mate --llm`.

The rules, to be written up short in plain English:

- Commands are tab-completed, not typed. Pick names a human would guess and that complete early. List the targets in full (`mate --list`, `just --list`, `npm run`) before adding or renaming a target, and fit the new name to the whole list.
- Use this palette first, with the same meaning everywhere: `install` (set up the environment), `format`, `lint` (linters and type checks), `test` (normal suite; other suites are `test-*`, such as `test-e2e`; slow, paid or flaky suites stay out of `test` but keep the prefix), `check` (everything a change must pass before it lands), `build` (produce what is deployed), `serve` (run everything needed locally together, rebuilding and reloading on changes; not `dev` or `run`), `deploy` (ship everything that changed), `publish` (push pure content such as audio files and feeds), `release` (publish a library or tool version), `clean` (remove generated files).
- Names are verbs, or verb-noun for domain work (`import-statements`). No vague verbs: `update`, `sync`, `refresh`, `process`. Group related commands with a shared prefix.
- Prefer one broad command that does the right thing over narrow ones that need decisions: `deploy`, not `deploy-api` plus `deploy-site`. If a part must sometimes run alone, detect it or add an argument. Steps of a broad command are its prerequisites, not public targets.
- One-off scripts (migrations, bucket setup) get no target. Document how to run them where they live, and delete them when done.
- No aliases, no `help` or `list` targets (`mate --list` does that), no synonyms for palette words (`fmt`, `typecheck`, `dist`, `package`, `sync`, `setup`).
- In projects mostly committed by other people, keep their names.

Room in `--llm`: the section grows the guidance. That is intended, since naming is now part of what mate teaches; keep `docs/naming.md` under about 50 lines.

Out of scope: renaming make-mate's own Makefile targets (it has `fmt`, `help`, `list`, `package`), and a `mate --lint-names` check. Both were proposed and need separate decisions.

## Acceptance Criteria

- [x] `prints_llm_guidance` in `tests/completion_contract.rs` asserts that `mate --llm` output contains the full text of `docs/naming.md` (read the file in the test) and the URL `https://github.com/Singletoned/make-mate/blob/main/docs/naming.md`.
- [x] `README.md` links to `docs/naming.md`.

## Plan

Write the shared naming guide, embed it in agent guidance with its URL, link and format it, and extend the CLI contract test; run project checks and commit.

## Notes

### 2026-12-15T13:24:08Z brisk-ginger-adder

The guidance contract test failed on stdout.contains(&naming) when the embedded print was removed, and passed with it restored. make taidy failed on existing Rust 2024 let chains; unrelated partial formatter changes were reverted and a separate improvement suggested. make fmt succeeded.

### 2026-12-15T13:25:49Z jolly-fawn-jay

Reviewed: Naming guidance matches the requested rules and is embedded before the compatibility section; Makefile includes it in taidy. `make check` and `make test` pass.
1: pass - `cargo test --test completion_contract prints_llm_guidance` passes; independently removing the embedded print failed on `stdout.contains(&naming)`, and removing the URL failed on its URL assertion.
2: pass - `README.md` links to `docs/naming.md` in the `mate --llm` sentence.

## Summary

Added shared target naming rules, embedded them in agent guidance with the canonical URL, linked the guide from the README, and extended the CLI contract test. make test, make check, and make fmt pass; make taidy fails on existing Rust 2024 syntax and was reported separately.

## History

- 2026-12-15T11:16:15Z zesty-dusky-yellowhammer → backlog
- 2026-12-15T11:16:16Z zesty-dusky-yellowhammer: changed notes
- 2026-12-15T11:18:04Z zesty-dusky-yellowhammer: replaced notes; changed title, labels, difficulty, description, acceptance criteria
- 2026-12-15T11:18:04Z zesty-dusky-yellowhammer backlog → planning
- 2026-12-15T11:18:04Z zesty-dusky-yellowhammer: changed labels
- 2026-12-15T11:18:44Z zesty-dusky-yellowhammer: changed labels, description
- 2026-12-15T11:19:18Z zesty-dusky-yellowhammer: changed description
- 2026-12-15T11:19:21Z zesty-dusky-yellowhammer planning → todo
- 2026-12-15T11:20:16Z zesty-dusky-yellowhammer: renumbered from TASK-P8W48P
- 2026-12-15T13:23:03Z brisk-ginger-adder todo → doing
- 2026-12-15T13:23:04Z brisk-ginger-adder: ran work with agent_command
- 2026-12-15T13:23:13Z brisk-ginger-adder: wrote the plan
- 2026-12-15T13:24:08Z brisk-ginger-adder: changed notes
- 2026-12-15T13:24:13Z brisk-ginger-adder: changed summary
- 2026-12-15T13:24:13Z brisk-ginger-adder: changed owner
- 2026-12-15T13:24:13Z brisk-ginger-adder doing → review
- 2026-12-15T13:25:19Z jolly-fawn-jay: ran review with agent_command
- 2026-12-15T13:25:49Z jolly-fawn-jay: changed notes; ticked acceptance criteria
- 2026-12-15T13:25:49Z jolly-fawn-jay review → done
