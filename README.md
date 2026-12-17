# make-mate

[![CI](https://img.shields.io/github/actions/workflow/status/singletoned/make-mate/ci.yml?branch=main&label=CI)](https://github.com/singletoned/make-mate/actions/workflows/ci.yml) [![PyPI version](https://img.shields.io/pypi/v/make-mate)](https://pypi.org/project/make-mate/) [![MIT license](https://img.shields.io/badge/license-MIT-blue)](https://github.com/singletoned/make-mate/blob/main/LICENSE)

`mate` adds task discovery, tab completion, and positional arguments to Makefiles. It's a thin, zero-dependency Rust wrapper around GNU Make: your teammates can keep using plain `make` without installing anything.

![mate demo](docs/demo.gif)

```make
.PHONY: greet

# args: name greeting?=Hello
greet: ## greet someone
	@printf '%s, %s!\n' "$(GREETING)" "$(NAME)"
```

```console
$ mate --list
greet <name> [greeting=Hello]  greet someone
$ mate greet 'Ada Lovelace'
Hello, Ada Lovelace!
```

Under the hood, `mate` runs plain `make`:

```sh
make greet NAME='Ada Lovelace' GREETING=Hello
```

## Install

Install from [PyPI](https://pypi.org/project/make-mate/) with [uv](https://docs.astral.sh/uv/):

```sh
uv tool install make-mate
```

Prebuilt wheels cover Linux x86-64 (glibc 2.28+) and Apple Silicon macOS 11+. Requires GNU Make (`make`) on your `PATH`. Windows is untested.

To build from source (Rust 1.88+):

```sh
cargo install --git https://github.com/singletoned/make-mate --locked
```

See [GitHub Releases](https://github.com/singletoned/make-mate/releases) for release notes.

## Usage

- Works on existing Makefiles with no extra markup.
- Add `##` for task descriptions and `# args:` for positional arguments (overridable with normal `KEY=value` assignments).
- Run `mate --makefile-syntax` for a quick reference, or `mate --llm` for coding-agent guidance.
- See [Makefile conventions](docs/conventions.md) and [target naming rules](docs/naming.md) for details.

> Only use `mate` on Makefiles you trust: listing and completion ask GNU Make to parse the file, which can evaluate `$(shell ...)` expressions.

## Shell completion

Try it in zsh (with `compinit` enabled):

```sh
source <(mate --shell-completion zsh)
```

Then type `mate ` and press Tab in any directory with a `Makefile`. See [shell setup](docs/completion.md) for Bash, fish, and permanent installation.

## Development

Run the lint, test, and smoke-check suite with:

```sh
make check
```

Shell integration tests require Bash, zsh, and fish. See [releasing](docs/releasing.md) for the wheel build and release process.

## License

[MIT](LICENSE)
