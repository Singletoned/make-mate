.PHONY: check install format lint test test-contract test-shells test-smoke build release clean

check: lint test test-smoke ## run all checks required before landing

install: ## install the current checkout as the local mate command
	cargo install --path . --locked --force

format: ## format source and supported project files
	cargo fmt
	taidy Cargo.toml pyproject.toml src/main.rs src/lib.rs Makefile README.md docs/project.md docs/conventions.md docs/completion.md docs/naming.md tests/completion_contract.rs tests/shell_completion.rs tests/fixtures/basic/Makefile tests/fixtures/phony-filter/Makefile

lint: ## check formatting and lint all Rust targets
	cargo fmt --check
	cargo clippy --locked --all-targets -- -D warnings

test: ## run all Rust tests
	cargo test

test-contract: ## run completion contract integration tests
	cargo test --test completion_contract

test-shells: ## run shell completion smoke tests
	cargo test --test shell_completion

test-smoke: ## run quick local smoke checks
	cargo run --quiet --bin mate -- --version
	cargo run --quiet --bin mate -- --list
	cargo run --quiet --bin mate -- --complete -- --
	cargo run --quiet --bin mate -- -f tests/fixtures/basic/Makefile --complete -- rel
	cargo run --quiet --bin mate -- -f tests/fixtures/basic/Makefile --complete -- release ""
	cargo run --quiet --bin mate -- -f tests/fixtures/basic/Makefile release 1.2.3

build: ## build Python wheels with maturin
	maturin build

# args: version
release: ## check, tag, and publish the specified version
	sh scripts/release.sh "$${VERSION:-}"

clean: ## remove build artifacts
	cargo clean
	dist=$$(find . -maxdepth 1 -type d -name dist -print); if [ -n "$$dist" ]; then rm -rf $$dist; fi
