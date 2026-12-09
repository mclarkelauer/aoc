# Advent of Code workspace

- Use Python 3.11 or newer.
- Place solutions in `YYYY/dayNN/solution.py` with `YYYY/dayNN/input.txt` for puzzle input.
- Each day class must subclass `aoclib.AocDay` and implement `solve_part1` and `solve_part2`.
- Keep parsing and solving logic testable without requiring command-line execution.
- Add pytest coverage under `YYYY/dayNN/test_solution.py`, preferably with example input.
- Use `aoclib` for shared utilities and standard logging; do not use `print` for diagnostics.
- Keep each day's input and output files local to that day's directory.
