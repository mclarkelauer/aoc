.PHONY: test test-days lint setup

setup:
	python3 -m venv .venv
	.venv/bin/python -m pip install -e '.[dev]'

test:
	.venv/bin/python -m pytest

test-days:
	.venv/bin/python run_tests.py --framework

lint:
	.venv/bin/python -m ruff check .
