#!/usr/bin/env python3
"""Create a new Advent of Code day from the template.

Works from any directory and without installing the project. Creates
``YYYY/dayNN/`` with ``solution.py``, ``test_solution.py``, ``__init__.py``
and an empty ``input.txt``.

Example:
    python new_day.py 2026 3
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from aoclib.cli import new_day  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(new_day(sys.argv[1:], root=ROOT))
