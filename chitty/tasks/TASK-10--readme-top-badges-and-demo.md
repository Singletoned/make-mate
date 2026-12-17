---
title: 'README top: badges and demo'
status: todo
labels:
  - docs
  - untestable
  - epic:public-repo
depends_on:
  - TASK-9
created: 2026-12-17
moved_from: TASK-TTP3HX
---

## Description

Ed promotes make-mate on his CV, so `README.md` is the first thing readers see on GitHub and PyPI. Its top should show that the project is maintained and, within one screen, what `mate` does.

Change the top of `README.md`:

- One row of shields.io badges under the `# make-mate` title: the `CI` workflow (`.github/workflows/ci.yml`) status on `main`, PyPI version, and MIT licence. No Python-versions badge: `mate` is a Rust binary shipped as a wheel, and PyPI has no Python classifiers for shields.io to show.
- Right after the opening sentence, a short demo: a plain-text `console` transcript of a real run against a small Makefile. Show the payoff, for example `mate --list` output and running a task with a positional argument. Plain text renders on both GitHub and PyPI and needs no recording tools, so do not add a GIF or asciinema recording. Keep it short. The existing "Try it" section stays as the full walkthrough, so cut repetition between the two.
- Link the GitHub Releases page (`https://github.com/singletoned/make-mate/releases`) as the place for release notes, for example in the install section. The project keeps no `CHANGELOG.md`: each release's notes go on its GitHub Release.

Out of scope: the opening sentence and the "alpha" wording (TASK-9), and other README sections.

## Acceptance Criteria

- [ ] The demo's command output matches a real run of the shown commands with the current `mate` against the Makefile the demo shows (prompts excluded).
- [ ] Each new image and link URL resolves (`curl -sfL -o /dev/null <url>` exits 0), and each badge image's text shows its intended value (CI status, current PyPI version, MIT), not a shields.io error such as "not found" or "missing".

## History

- 2026-12-17T19:30:05Z kind-yellow-crane → backlog
- 2026-12-17T19:30:05Z kind-yellow-crane: changed notes
- 2026-12-17T19:31:15Z kind-yellow-crane: replaced notes; changed title, labels, description, acceptance criteria
- 2026-12-17T19:31:19Z kind-yellow-crane: changed dependencies
- 2026-12-17T19:31:38Z kind-yellow-crane backlog → planning
- 2026-12-17T19:31:39Z kind-yellow-crane planning → cold-read
- 2026-12-17T19:32:03Z kind-yellow-crane: cold read
- 2026-12-17T19:32:03Z kind-yellow-crane cold-read → planning
- 2026-12-17T19:32:17Z kind-yellow-crane: changed acceptance criteria
- 2026-12-17T19:32:17Z kind-yellow-crane planning → cold-read
- 2026-12-17T19:32:45Z kind-yellow-crane: cold read
- 2026-12-17T19:32:45Z kind-yellow-crane cold-read → planning
- 2026-12-17T19:32:51Z kind-yellow-crane: changed description, acceptance criteria
- 2026-12-17T19:32:51Z kind-yellow-crane planning → cold-read
- 2026-12-17T19:33:15Z kind-yellow-crane: cold read
- 2026-12-17T19:33:16Z kind-yellow-crane cold-read → planning
- 2026-12-17T19:33:20Z kind-yellow-crane planning → todo
- 2026-12-17T19:33:50Z kind-yellow-crane: renumbered from TASK-TTP3HX
