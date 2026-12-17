---
title: Push main to GitHub
status: done
labels:
  - epic:public-repo
created: 2026-12-17
moved_from: TASK-MGJXZK
---

## Description

On 2026-12-17, local `main` was 20 commits ahead of `origin/main`, so GitHub shows code older than the v0.1.15 release on PyPI. The unpushed commits include the release workflow fix (c7e6dc8). The `v0.1.15` tag is already on GitHub.

Pushing is a person's call. From the main checkout:

```sh
git push origin main
```

## Acceptance Criteria

- [x] `git fetch && git rev-list --count origin/main..main` prints `0`.

## Notes

### 2026-12-17T19:52:45Z human

Reviewed:
1: pass - pushed at Ed's request on 2026-12-17 (5fc4640); `git rev-list --count origin/main..main` prints 0, and CI passed on the push.

## History

- 2026-12-17T19:30:05Z kind-yellow-crane → backlog
- 2026-12-17T19:30:05Z kind-yellow-crane: changed notes
- 2026-12-17T19:31:00Z kind-yellow-crane: replaced notes; changed title, labels, owner, description, acceptance criteria
- 2026-12-17T19:33:20Z kind-yellow-crane backlog → todo
- 2026-12-17T19:33:50Z kind-yellow-crane: renumbered from TASK-MGJXZK
- 2026-12-17T19:52:35Z kind-yellow-crane: changed owner; ticked acceptance criteria
- 2026-12-17T19:52:35Z kind-yellow-crane todo → review
- 2026-12-17T19:52:45Z human: changed notes
- 2026-12-17T19:52:45Z human review → done
