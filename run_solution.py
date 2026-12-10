#!/usr/bin/env python3
"""Run an Advent of Code solution from the workspace root.

Works from any directory and without installing the project. When the part is
omitted, both parts run and are labelled.

Examples:
    python run_solution.py 2026 2                    # both parts
    python run_solution.py 2026 2 1                  # only part 1 (bare answer)
    python run_solution.py 2026 2 --input example.txt
    python run_solution.py 2026 2 2 -o answer.txt --log-level DEBUG
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from aoclib.cli import run_problem  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(run_problem(sys.argv[1:], root=ROOT))
