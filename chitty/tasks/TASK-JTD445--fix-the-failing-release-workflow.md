---
title: Fix the failing Release workflow
status: dropped
created: 2026-12-17
provisional: true
---

## Description

Context: Ed promotes this repository on his CV, so its GitHub page is what recruiters and hiring engineers see. It needs to look like a solid, maintained open-source project. Found in a review of github.com/singletoned on 2026-12-17. A standard public-project checklist is being written in chitty; follow it once it exists.

The latest Release run (2026-11-20, v0.1.15) failed, so the Actions page shows a red cross. Find the cause and fix it so tagging a release is green end to end.

## Notes

### 2026-12-17T19:30:06Z kind-yellow-crane

Suggestion origin: /Users/singletoned/src/singletoned/cv

## Summary

Already fixed on `main` by c7e6dc8 ("Fetch the annotated tag before creating GitHub releases"): the `github-release` job now checks out the tag, so `--notes-from-tag` finds it. The failed v0.1.15 run used the old workflow. Once `main` is pushed (TASK-8), the next release shows green.

## History

- 2026-12-17T19:30:05Z kind-yellow-crane → backlog
- 2026-12-17T19:30:06Z kind-yellow-crane: changed notes
- 2026-12-17T19:30:31Z kind-yellow-crane: changed summary
- 2026-12-17T19:30:31Z kind-yellow-crane backlog → dropped
