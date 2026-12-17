---
title: 'Project metadata: one summary, author, lowercase URLs'
status: done
labels:
  - docs
  - untestable
  - epic:public-repo
created: 2026-12-17
moved_from: TASK-RSSCMP
---

## Description

Ed promotes make-mate on his CV, so its PyPI page, Cargo metadata and GitHub page must describe it the same way, with him as author.

Today:

- `pyproject.toml` and `Cargo.toml` both say "An easier make wrapper for task-style Makefiles". The README opens with a different, longer sentence.
- `pyproject.toml` `authors` is `make-mate contributors`. `Cargo.toml` has no `authors`.
- The GitHub URLs in `pyproject.toml` (`Repository` and `Issues` under `[project.urls]`) and `Cargo.toml` (`repository`) use `Singletoned`. Ed uses lowercase names, and GitHub URLs are not case-sensitive.
- The README's install section says "Install the alpha", and `pyproject.toml` has the `Development Status :: 3 - Alpha` classifier.

Change:

- Write one summary sentence of 80 characters or fewer that says what `mate` adds to an existing Makefile. Use it as `description` in both `pyproject.toml` and `Cargo.toml`. Rewrite the README's opening sentence so it begins with the same text (Markdown such as backticks aside); the rest of that paragraph may stay.
- Set the author to Ed Singleton: `authors = [{ name = "Ed Singleton" }]` in `pyproject.toml` and `authors = ["Ed Singleton"]` in `Cargo.toml`. Leave out the email address.
- Lowercase the owner in the GitHub URLs, keeping their paths: `https://github.com/singletoned/make-mate` and `https://github.com/singletoned/make-mate/issues`.
- Stop calling it alpha: remove "alpha" from the README install sentence and change the classifier to `Development Status :: 4 - Beta`.

Out of scope: the GitHub About box (TASK-7 sets it from this summary), README badges and demo (TASK-10), and cutting a release. PyPI shows the new metadata from the next release.

## Acceptance Criteria

- [x] `description` in `pyproject.toml` and `Cargo.toml` is the same string, 80 characters or fewer, and the README's opening sentence, with Markdown removed, begins with it.
- [x] `pyproject.toml` `authors` is `[{ name = "Ed Singleton" }]` and `Cargo.toml` `authors` is `["Ed Singleton"]`.
- [x] `Repository` and `Issues` in `pyproject.toml` and `repository` in `Cargo.toml` are `https://github.com/singletoned/make-mate` (plus `/issues` for `Issues`).
- [x] `make check` and `make build` pass.
- [x] `rg -ni alpha README.md docs pyproject.toml Cargo.toml` finds nothing, and `pyproject.toml` has the `Development Status :: 4 - Beta` classifier.

## Questions

- [x] Should make-mate stop calling itself alpha? A: drop "alpha" from the README and move the classifier to `Development Status :: 4 - Beta` (recommended: it is released, documented and in daily use, and "alpha" puts off people reading a CV). B: keep the alpha wording until a 1.0.

  A (Ed, 2026-12-17): drop alpha, move to Beta.

## Plan

Align both package descriptions, authors, repository URLs and release maturity with the README; run the requested checks and build, then hand off for review.

## Notes

### 2026-12-17T20:21:28Z friendly-lilac-falcon

Decided: summary wording -> mate adds task discovery, completion, and positional arguments to Makefiles. It captures the existing opening in fewer than 80 characters.

### 2026-12-17T20:22:08Z friendly-lilac-falcon

make format removed final newlines from three Makefiles; included its mechanical changes and suggested a fix to taidy. The TOML formatter warns that Cargo package.authors is deprecated, but the ticket explicitly requires it.

### 2026-12-17T20:23:33Z plucky-violet-badger

Reviewed: Metadata and documentation match the requested changes.
1: pass - Compared both descriptions and README opening; the shared sentence is 75 characters.
2: pass - Inspected both TOML author fields.
3: pass - Inspected all three lowercase repository URLs.
4: pass - `make check` and `make build` passed.
5: pass - `rg -ni alpha README.md docs pyproject.toml Cargo.toml` returned no matches; inspected the Beta classifier.

## Summary

Aligned package and README summaries, author, lowercase repository URLs and beta status. Metadata assertions, alpha search, make check and make build passed; make format also produced mechanical Makefile changes.

## History

- 2026-12-17T19:30:05Z kind-yellow-crane → backlog
- 2026-12-17T19:30:05Z kind-yellow-crane: changed notes
- 2026-12-17T19:30:51Z kind-yellow-crane: replaced notes; changed title, labels, description, acceptance criteria, questions
- 2026-12-17T19:31:38Z kind-yellow-crane backlog → planning
- 2026-12-17T19:31:39Z kind-yellow-crane planning → cold-read
- 2026-12-17T19:31:57Z kind-yellow-crane: cold read
- 2026-12-17T19:31:57Z kind-yellow-crane cold-read → planning
- 2026-12-17T19:32:17Z kind-yellow-crane: changed description, acceptance criteria
- 2026-12-17T19:33:20Z kind-yellow-crane: changed notes
- 2026-12-17T19:33:20Z kind-yellow-crane planning → to-plan
- 2026-12-17T19:33:50Z kind-yellow-crane: renumbered from TASK-RSSCMP
- 2026-12-17T19:49:34Z kind-yellow-crane to-plan → planning
- 2026-12-17T19:49:42Z kind-yellow-crane: replaced notes; changed description, acceptance criteria, questions
- 2026-12-17T19:49:43Z kind-yellow-crane planning → cold-read
- 2026-12-17T19:50:00Z kind-yellow-crane: cold read
- 2026-12-17T19:50:00Z kind-yellow-crane cold-read → planning
- 2026-12-17T19:50:07Z kind-yellow-crane planning → todo
- 2026-12-17T20:21:03Z friendly-lilac-falcon todo → doing
- 2026-12-17T20:21:17Z friendly-lilac-falcon: ran work with agent_command
- 2026-12-17T20:21:28Z friendly-lilac-falcon: changed notes; wrote the plan
- 2026-12-17T20:22:08Z friendly-lilac-falcon: changed owner, notes, summary
- 2026-12-17T20:22:08Z friendly-lilac-falcon doing → review
- 2026-12-17T20:23:14Z plucky-violet-badger: ran review with agent_command
- 2026-12-17T20:23:33Z plucky-violet-badger: changed notes; ticked acceptance criteria
- 2026-12-17T20:23:33Z plucky-violet-badger review → done
