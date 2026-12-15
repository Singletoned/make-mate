---
title: Make the target-naming rules reach agents in projects without mate
status: dropped
created: 2026-12-15
provisional: true
---

## Description

### Why

Follow-up to the waiting suggestion "Add target-naming guidance to mate
--llm" (169f1e28, 2026-12-15). The owner decided (2026-12-15) that the
naming rules apply to every project's task runner (make, just, npm
scripts), whether or not it uses mate, and that make-mate's own docs should
carry them; there will be no separate pointer in the owner's global agent
guidance. An agent in a Justfile or npm project will never run
`mate --llm`, so it needs another way to find them.

### Proposal

- Say at the top of the `mate --llm` naming section that the rules apply to
  any task runner.
- Publish the same section where agents and people find it without mate
  installed: a `docs/naming.md` (or README section) in make-mate, with a
  stable URL, and have `mate --llm` print that URL.
- Keep one source for the text (for example, generate the `--llm` section
  from the doc, or test that they match), so the two never drift.

## Notes

### 2026-12-15T11:16:16Z zesty-dusky-yellowhammer

Suggestion origin: echonomicon

## Summary

Merged into TASK-2, which publishes docs/naming.md and includes it in mate --llm.

## History

- 2026-12-15T11:16:16Z zesty-dusky-yellowhammer → backlog
- 2026-12-15T11:16:16Z zesty-dusky-yellowhammer: changed notes
- 2026-12-15T11:18:07Z zesty-dusky-yellowhammer: changed summary
- 2026-12-15T11:18:07Z zesty-dusky-yellowhammer backlog → dropped
