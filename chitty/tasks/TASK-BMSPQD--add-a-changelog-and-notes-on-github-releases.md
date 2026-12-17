---
title: Add a CHANGELOG and notes on GitHub Releases
status: dropped
created: 2026-12-17
provisional: true
---

## Description

Context: Ed promotes this repository on his CV, so its GitHub page is what recruiters and hiring engineers see. It needs to look like a solid, maintained open-source project. Found in a review of github.com/singletoned on 2026-12-17. A standard public-project checklist is being written in chitty; follow it once it exists.

There is one GitHub Release (v0.1.15) but no CHANGELOG. Keep CHANGELOG.md and have the release workflow put its notes on each GitHub Release.

## Notes

### 2026-12-17T19:30:05Z kind-yellow-crane

Suggestion origin: /Users/singletoned/src/singletoned/cv

## Summary

GitHub Releases already carry the notes: `scripts/release.sh` has Pi draft them into the annotated tag, and `release.yml` publishes them with `gh release create --notes-from-tag`. A separate `CHANGELOG.md` would repeat them. TASK-10 links the Releases page from the README instead.

## History

- 2026-12-17T19:30:05Z kind-yellow-crane → backlog
- 2026-12-17T19:30:05Z kind-yellow-crane: changed notes
- 2026-12-17T19:30:32Z kind-yellow-crane: changed summary
- 2026-12-17T19:30:32Z kind-yellow-crane backlog → dropped
