.PHONY: setup init update test lint mypy check build clean


setup:
	uv python install

init:
	uv sync --locked

update:
	uv lock --upgrade
	uv sync

test:
	uv run pytest --verbose --color=yes --junit-xml=src/tests/results.xml -o junit_family=xunit1 src/tests

lint:
	uv run ruff check src/yacal

mypy:
	uv run mypy src/yacal

check: mypy lint test

build:
	rm -rf dist
	uv build

publish: build
	twine upload dist/*

clean:
	rm -rf .mypy_cache .pytest_cache dist .venv
