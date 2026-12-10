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

Scaffold a day with:

```bash
python new_day.py 2026 8
```

This creates `2026/day08/solution.py`, `test_solution.py`, `__init__.py`, and an empty `input.txt`
(plus `2026/__init__.py` for a new year). `new_day.py` works from any directory without installing
the project; `.venv/bin/aoc-new 2026 8` does the same from the workspace root once installed. You can also copy `template/solution.py` and `template/test_solution.py` manually.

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

Use the unified runner with year, day, and an optional part:

```bash
python run_solution.py 2026 1                    # both parts, labelled "Part 1: ..."
python run_solution.py 2026 1 2                  # one part, bare answer
python run_solution.py 2026 1 1 --input example.txt
python run_solution.py 2026 1 --output 2026/day01/result.txt --log-level DEBUG
```

When `--input` is omitted, the runner uses `YYYY/dayNN/input.txt` beside the solution. A part that
raises `NotImplementedError` is reported as `not implemented` when running both parts.
`run_solution.py` works from any directory without installing the project; the installed
`.venv/bin/aoc-run` takes the same arguments from the workspace root.

## Test

```bash
.venv/bin/python -m pytest
.venv/bin/python -m pytest YYYY/dayNN/test_solution.py
```

`run_tests.py` discovers every `YYYY/dayNN/` directory automatically, runs each day's tests in
its own pytest process, and prints a per-day summary:

```bash
.venv/bin/python run_tests.py                # all days, all years
.venv/bin/python run_tests.py 2026           # one year
.venv/bin/python run_tests.py 2026 2         # one day
.venv/bin/python run_tests.py --framework    # include the aoclib tests in tests/
.venv/bin/python run_tests.py -v -- -k part1 # show all output; pass extra args to pytest
make test-days                               # all days plus framework tests
```
