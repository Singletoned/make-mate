---
title: 'README top: badges and demo'
status: done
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

- [x] The demo's command output matches a real run of the shown commands with the current `mate` against the Makefile the demo shows (prompts excluded).
- [x] Each new image and link URL resolves (`curl -sfL -o /dev/null <url>` exits 0), and each badge image's text shows its intended value (CI status, current PyPI version, MIT), not a shields.io error such as "not found" or "missing".

## Plan

Add linked CI, PyPI and licence badges and a concise real-run demo; streamline the existing walkthrough, link release notes, and verify the transcript and URLs.

## Notes

### 2026-12-17T20:25:35Z upbeat-amber-gannet

Verified the demo with cargo build --locked and target/debug/mate in a scratch directory. All new URLs returned success; badge values were passing, v0.1.15 and MIT.

### 2026-12-17T20:27:09Z upbeat-bronze-falcon

Reviewed: README demo and badges meet the ticket.
1: pass - Built with `cargo build --locked`, extracted the shown Makefile and ran `mate --list` and `mate greet Ada`; output matches the transcript exactly.
2: pass - `curl -sfL` returned 0 for all seven new image and link URLs; badge SVG titles show CI: passing, pypi: v0.1.15 and license: MIT. The PyPI JSON API reports version 0.1.15.

## Summary

Added linked CI, PyPI and MIT badges, a verified short demo, and a release notes link; streamlined the existing walkthrough.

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
- 2026-12-17T20:24:41Z upbeat-amber-gannet todo → doing
- 2026-12-17T20:24:50Z upbeat-amber-gannet: ran work with agent_command
- 2026-12-17T20:25:04Z upbeat-amber-gannet: wrote the plan
- 2026-12-17T20:25:35Z upbeat-amber-gannet: changed notes, summary
- 2026-12-17T20:25:39Z upbeat-amber-gannet: changed owner
- 2026-12-17T20:25:39Z upbeat-amber-gannet doing → review
- 2026-12-17T20:26:46Z upbeat-bronze-falcon: ran review with agent_command
- 2026-12-17T20:27:09Z upbeat-bronze-falcon: changed notes; ticked acceptance criteria
- 2026-12-17T20:27:09Z upbeat-bronze-falcon review → done
