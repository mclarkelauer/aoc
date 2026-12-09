"""Command-line utilities for creating Advent of Code day folders."""

from __future__ import annotations

import argparse
import importlib.util
import inspect
import sys
from pathlib import Path

from .framework import AocDay


def new_day(argv: list[str] | None = None) -> int:
    """Create one year's day folder from the solution template."""
    parser = argparse.ArgumentParser(description="Create an Advent of Code day")
    parser.add_argument("year", type=int)
    parser.add_argument("day", type=int, choices=range(1, 26))
    args = parser.parse_args(argv)

    root = Path.cwd()
    day_dir = root / str(args.year) / f"day{args.day:02d}"
    if day_dir.exists():
        parser.error(f"Day directory already exists: {day_dir}")

    day_dir.mkdir(parents=True)
    template = root / "template"

    solution = (template / "solution.py").read_text(encoding="utf-8")
    solution = solution.replace("YYYY", str(args.year)).replace("NN", f"{args.day:02d}")
    solution = solution.replace("DayNN", f"Day{args.day:02d}")
    (day_dir / "solution.py").write_text(solution, encoding="utf-8")

    test = (template / "test_solution.py").read_text(encoding="utf-8")
    test = test.replace("YYYY", str(args.year)).replace("NN", f"{args.day:02d}")
    test = test.replace("DayNN", f"Day{args.day:02d}")
    (day_dir / "test_solution.py").write_text(test, encoding="utf-8")

    (day_dir / "__init__.py").write_text("", encoding="utf-8")
    (day_dir / "input.txt").write_text("", encoding="utf-8")

    print(day_dir)
    return 0


def load_day(year: int, day: int, *, root: Path | None = None) -> AocDay:
    """Load and instantiate a day's AocDay implementation."""
    root = root or Path.cwd()
    solution_path = root / str(year) / f"day{day:02d}" / "solution.py"
    if not solution_path.is_file():
        raise FileNotFoundError(f"Solution not found: {solution_path}")

    module_name = f"aoc_{year}_day{day:02d}_solution"
    spec = importlib.util.spec_from_file_location(module_name, solution_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not load solution: {solution_path}")

    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    day_classes = [
        value
        for value in vars(module).values()
        if inspect.isclass(value)
        and issubclass(value, AocDay)
        and value is not AocDay
    ]
    if len(day_classes) != 1:
        raise RuntimeError(
            f"Expected exactly one AocDay subclass in {solution_path}, "
            f"found {len(day_classes)}"
        )

    return day_classes[0]()


def run_problem(argv: list[str] | None = None) -> int:
    """Run either part of any Advent of Code solution."""
    parser = argparse.ArgumentParser(description="Run an Advent of Code solution")
    parser.add_argument("year", type=int)
    parser.add_argument("day", type=int, choices=range(1, 26))
    parser.add_argument("part", type=int, choices=(1, 2))
    parser.add_argument("-i", "--input", type=Path, help="Input file")
    parser.add_argument("-o", "--output", type=Path,
                        help="Output file; omit or use '-' for stdout")
    parser.add_argument(
        "--log-level",
        default="INFO",
        choices=("DEBUG", "INFO", "WARNING", "ERROR"),
    )
    args = parser.parse_args(argv)

    try:
        day = load_day(args.year, args.day)
    except (FileNotFoundError, ImportError, RuntimeError) as exc:
        parser.error(str(exc))

    day_args = [str(args.part), "--log-level", args.log_level]
    if args.input is not None:
        day_args.extend(["--input", str(args.input)])
    if args.output is not None:
        day_args.extend(["--output", str(args.output)])
    return day.run(day_args)


def run_main() -> None:
    raise SystemExit(run_problem(sys.argv[1:]))


def main() -> None:
    raise SystemExit(new_day(sys.argv[1:]))
