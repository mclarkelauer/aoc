"""Command-line utilities for creating Advent of Code day folders."""

from __future__ import annotations

import argparse
import importlib.util
import inspect
import sys
from pathlib import Path

from .framework import AocDay
from .logging import configure_logging


def new_day(argv: list[str] | None = None, *, root: Path | None = None) -> int:
    """Create one year's day folder from the solution template."""
    parser = argparse.ArgumentParser(description="Create an Advent of Code day")
    parser.add_argument("year", type=int)
    parser.add_argument("day", type=int, choices=range(1, 26))
    args = parser.parse_args(argv)

    root = root or Path.cwd()
    year_dir = root / str(args.year)
    day_dir = year_dir / f"day{args.day:02d}"
    if day_dir.exists():
        parser.error(f"Day directory already exists: {day_dir}")

    day_dir.mkdir(parents=True)
    year_init = year_dir / "__init__.py"
    if not year_init.exists():
        year_init.write_text("", encoding="utf-8")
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


def run_problem(argv: list[str] | None = None, *, root: Path | None = None) -> int:
    """Run one or both parts of any Advent of Code solution.

    With a part, only that part's answer is written, unlabelled. Without a part,
    both parts run and each answer is labelled ``Part N: answer``.
    """
    parser = argparse.ArgumentParser(description="Run an Advent of Code solution")
    parser.add_argument("year", type=int)
    parser.add_argument("day", type=int, choices=range(1, 26))
    parser.add_argument("part", nargs="?", type=int, choices=(1, 2),
                        help="Part to run; omit to run both parts")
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
        day = load_day(args.year, args.day, root=root)
    except (FileNotFoundError, ImportError, RuntimeError) as exc:
        parser.error(str(exc))

    if args.part is None:
        return _run_both_parts(day, args)

    day_args = [str(args.part), "--log-level", args.log_level]
    if args.input is not None:
        day_args.extend(["--input", str(args.input)])
    if args.output is not None:
        day_args.extend(["--output", str(args.output)])
    return day.run(day_args)


def _run_both_parts(day: AocDay, args: argparse.Namespace) -> int:
    """Solve both parts from one input read and report labelled answers."""
    configure_logging(args.log_level)
    input_path = args.input or day.default_input
    day.logger.info("Reading input from %s", input_path)
    data = input_path.read_text(encoding="utf-8")

    lines = []
    for part, solver in ((1, day.solve_part1), (2, day.solve_part2)):
        day.logger.info("Solving part %d", part)
        try:
            result = solver(data)
        except NotImplementedError:
            result = "not implemented"
        lines.append(f"Part {part}: {result}")
    text = "\n".join(lines)

    if args.output is None or str(args.output) == "-":
        print(text)
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text + "\n", encoding="utf-8")
        day.logger.info("Wrote results to %s", args.output)
    return 0


def run_main() -> None:
    raise SystemExit(run_problem(sys.argv[1:]))


def main() -> None:
    raise SystemExit(new_day(sys.argv[1:]))
