---
title: 'Lint target names: mate --lint-names'
status: backlog
labels:
  - feature
depends_on:
  - TASK-2
created: 2026-12-15
moved_from: TASK-Y8X7JD
---

## Description

A deterministic check that flags Makefile target names breaking the rules in `docs/naming.md` (TASK-2), because checks beat guidance agents must remember. Proposed by echonomicon on 2026-12-15; the owner wants it ticketed but not yet planned.

Flag: public targets that are known synonyms of palette words (`dev`, `run`, `fmt`, `typecheck`, `dist`, `package`, `sync`, `setup`), `help` or `list` targets, vague verbs (`update`, `sync`, `refresh`, `process`), and narrow splits such as `*-deploy` beside or instead of `deploy`.

Open questions for planning: a separate `mate --lint-names` flag or a warning in `mate --list`; whether to flag names that do not start with a verb (hard to check without a word list); how a project opts out for names it inherited from other people.

## History

- 2026-12-15T11:24:55Z zesty-dusky-yellowhammer → backlog
- 2026-12-15T11:27:07Z zesty-dusky-yellowhammer: renumbered from TASK-Y8X7JD
