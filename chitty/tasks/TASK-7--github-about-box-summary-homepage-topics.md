---
title: 'GitHub About box: summary, homepage, topics'
status: todo
labels:
  - epic:public-repo
  - untestable
  - owner:human
depends_on:
  - TASK-9
created: 2026-12-17
moved_from: TASK-K9D2G4
---

## Description

The GitHub repo page has no description, homepage or topics. Ed promotes make-mate on his CV, so the About box is one of the first things a reader sees.

This changes a public page, so a person runs it once TASK-9 has landed and `main` is pushed. Use the `description` from `pyproject.toml`:

```sh
gh repo edit singletoned/make-mate \
  --description "$(python3 -c 'import tomllib; print(tomllib.load(open("pyproject.toml","rb"))["project"]["description"])')" \
  --homepage https://pypi.org/project/make-mate/ \
  --add-topic make --add-topic makefile --add-topic task-runner \
  --add-topic cli --add-topic shell-completion --add-topic rust \
  --add-topic ai-agents
```

## Acceptance Criteria

- [ ] `gh repo view singletoned/make-mate --json description,homepageUrl,repositoryTopics` shows the `pyproject.toml` description, the PyPI homepage and the topics above.

## History

- 2026-12-17T19:30:05Z kind-yellow-crane → backlog
- 2026-12-17T19:30:05Z kind-yellow-crane: changed notes
- 2026-12-17T19:31:00Z kind-yellow-crane: replaced notes; changed title, labels, owner, dependencies, description, acceptance criteria
- 2026-12-17T19:33:21Z kind-yellow-crane backlog → todo
- 2026-12-17T19:33:50Z kind-yellow-crane: renumbered from TASK-K9D2G4
