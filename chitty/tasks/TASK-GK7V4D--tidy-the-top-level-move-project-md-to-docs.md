---
title: 'Tidy the top level: move PROJECT.md to docs/'
status: dropped
created: 2026-12-17
provisional: true
---

## Description

Context: Ed promotes this repository on his CV, so its GitHub page is what recruiters and hiring engineers see. It needs to look like a solid, maintained open-source project. Found in a review of github.com/singletoned on 2026-12-17. A standard public-project checklist is being written in chitty; follow it once it exists.

PROJECT.md sits at the root. Move it under docs/ so the root shows README, LICENSE and code.

## Notes

### 2026-12-17T19:30:05Z kind-yellow-crane

Suggestion origin: /Users/singletoned/src/singletoned/cv

## Summary

Done directly on a hotfix branch: `PROJECT.md` is now `docs/project.md`, and the `format` target in `Makefile` uses the new path.

## History

- 2026-12-17T19:30:05Z kind-yellow-crane → backlog
- 2026-12-17T19:30:05Z kind-yellow-crane: changed notes
- 2026-12-17T19:33:49Z kind-yellow-crane: changed summary
- 2026-12-17T19:33:49Z kind-yellow-crane backlog → dropped
