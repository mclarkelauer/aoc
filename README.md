# Advent of Code

A Python workspace for solving Advent of Code puzzles. Each year and day has a dedicated folder.

## Layout

```text
src/aoclib/         Shared framework and utilities
template/           Copy-ready day solution and test
YYYY/dayNN/         One solution file and input file per day
  solution.py
  input.txt
  test_solution.py
tests/              Framework tests
```

## Setup

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -e '.[dev]'
```

## Start a day

After installing the project, scaffold a day with:

```bash
.venv/bin/aoc-new 2026 8
```

This creates `2026/day08/solution.py`, `test_solution.py`, `__init__.py`, and an empty `input.txt`. You can also copy `template/solution.py` and `template/test_solution.py` manually.

## Run a solution

From the workspace root:

```bash
python YYYY/dayNN/solution.py 1 --input YYYY/dayNN/input.txt
python YYYY/dayNN/solution.py 2 --input YYYY/dayNN/input.txt
python YYYY/dayNN/solution.py 1 --input YYYY/dayNN/input.txt --output result.txt
```

When `--input` is omitted, the day reads `input.txt` beside `solution.py`. Results print to stdout by default. Use `--output` or `-o` to write to a file.

Logging is standardized through `aoclib.logging`. Use `--log-level DEBUG`, `INFO`, `WARNING`, or `ERROR`.

## Run any solution

Use the unified runner with year, day, and part:

```bash
.venv/bin/aoc-run 2026 1 1
.venv/bin/aoc-run 2026 1 2 --input 2026/day01/input.txt
.venv/bin/aoc-run 2026 1 1 --output 2026/day01/result.txt --log-level DEBUG
```

When `--input` is omitted, the runner uses `YYYY/dayNN/input.txt` beside the solution.

## Test

```bash
.venv/bin/python -m pytest
.venv/bin/python -m pytest YYYY/dayNN/test_solution.py
```
