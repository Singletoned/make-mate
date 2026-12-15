## Naming targets

These rules apply to any task runner, including make, just, and npm scripts.
Commands are tab-completed, not typed: choose names people can guess and complete early.
Before adding or renaming a target, list all targets (`mate --list`, `just --list`, or `npm run`) and fit the name to the whole list.

Use this palette first, with the same meaning everywhere:

- `install`: set up the environment.
- `format`: format files.
- `lint`: run linters and type checks.
- `test`: run the normal suite. Name other suites `test-*`, such as `test-e2e`; keep slow, paid, or flaky suites out of `test`.
- `check`: run everything a change must pass before it lands.
- `build`: produce what is deployed.
- `serve`: run everything needed locally together, rebuilding and reloading on changes; not `dev` or `run`.
- `deploy`: ship everything that changed.
- `publish`: push pure content such as audio files and feeds.
- `release`: publish a library or tool version.
- `clean`: remove generated files.

Use verbs, or verb-noun names for domain work such as `import-statements`.
Avoid vague verbs such as `update`, `sync`, `refresh`, and `process`; group related commands with a shared prefix.
Prefer one broad command that does the right thing: use `deploy`, not `deploy-api` and `deploy-site`.
If a part must sometimes run alone, detect it or add an argument. Make steps prerequisites, not public targets.

Give one-off scripts, such as migrations and bucket setup, no target. Document how to run them where they live, and delete them when done.
Do not add aliases, `help` or `list` targets (`mate --list` does that), or palette synonyms such as `fmt`, `typecheck`, `dist`, `package`, `sync`, and `setup`.
In projects mostly committed by other people, keep their names.
