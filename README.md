# make-mate

`mate` adds task discovery, tab completion, and positional arguments to the Makefile you already have. It's a thin wrapper around GNU Make: your teammates can keep using plain `make` without installing anything new.

## Install

Install the alpha from [PyPI](https://pypi.org/project/make-mate/) with [uv](https://docs.astral.sh/uv/):

```sh
uv tool install make-mate
mate --version
```

Prebuilt wheels are available for Linux x86-64 (glibc 2.28+) and macOS 11+ on Apple Silicon. You still need GNU Make available as `make` on your `PATH`.

To build from source, clone the repository and run `cargo install --path . --locked` from the checkout with Rust 1.88 or newer. Windows is not tested.

## Try it

In a scratch directory, save this as `Makefile` (use a tab before the recipe):

```make
.PHONY: greet

# args: name greeting?=Hello
greet: ## greet someone
	@printf '%s, %s!\n' "$(GREETING)" "$(NAME)"
```

Discover tasks and their arguments:

```console
$ mate --list
greet <name> [greeting=Hello]  greet someone
```

Run the task either way:

```sh
mate greet 'Ada Lovelace'
make greet NAME='Ada Lovelace' GREETING=Hello
```

Both print `Hello, Ada Lovelace!`. A named assignment such as `GREETING=Hi` overrides a declared argument. You can list and complete tasks in existing Makefiles without adding metadata. Use `##` for descriptions and `# args:` for positional arguments. See the [Makefile conventions](docs/conventions.md), or run `mate --makefile-syntax` for a quick reference and `mate --llm` for coding-agent guidance, including [target naming rules](docs/naming.md).

Only use `mate` with Makefiles you trust: listing and completion ask GNU Make to read the file, which can evaluate expressions such as `$(shell ...)`.

## Shell completion

In zsh, with `compinit` already initialized:

```sh
mate --shell-completion zsh > /tmp/mate.zsh
source /tmp/mate.zsh
```

Type `mate ` and press Tab in your example directory. See [shell setup](docs/completion.md) for Bash, fish, and persistent installation.

## Development

Install Bash, zsh, and fish to run the shell integration tests. Useful commands:

```sh
make check
make test
make smoke
cargo fmt --check
cargo clippy --locked --all-targets -- -D warnings
```

See [releasing](docs/releasing.md) for the wheel build and release process.

## License

[MIT](LICENSE).
