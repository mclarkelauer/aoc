#!/usr/bin/env python3
"""Run the tests for every Advent of Code day in the workspace.

Days are discovered automatically: any ``YYYY/dayNN/`` directory is picked up,
so new days (and new years) are tested without editing this script.

Each day runs in its own pytest process. Year directories such as ``2026`` are
not valid Python package names, so pytest imports day tests as ``dayNN.*``;
isolating each day keeps ``2025/day01`` and ``2026/day01`` from colliding.

Examples:
    python run_tests.py                 # every day of every year
    python run_tests.py 2026            # every day of 2026
    python run_tests.py 2026 2          # only 2026 day 02
    python run_tests.py --framework     # also run the aoclib tests in tests/
    python run_tests.py -v              # show pytest output for every day
    python run_tests.py -- -k part1     # forward extra arguments to pytest
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent
YEAR_PATTERN = re.compile(r"^\d{4}$")
DAY_PATTERN = re.compile(r"^day(\d{2})$")

# pytest exit code meaning "no tests were collected".
PYTEST_NO_TESTS = 5


@dataclass(frozen=True)
class Target:
    label: str
    path: Path

    @property
    def has_tests(self) -> bool:
        return any(self.path.glob("test_*.py")) or any(self.path.glob("*_test.py"))


@dataclass
class Result:
    target: Target
    status: str
    passed: int = 0
    failed: int = 0
    errors: int = 0
    skipped: int = 0
    output: str = ""

    @property
    def ok(self) -> bool:
        return self.status not in {"FAIL", "ERROR"}


def discover_days(year: int | None = None, day: int | None = None) -> list[Target]:
    """Find every ``YYYY/dayNN`` directory, optionally filtered by year and day."""
    targets: list[Target] = []
    for year_dir in sorted(ROOT.iterdir()):
        if not (year_dir.is_dir() and YEAR_PATTERN.match(year_dir.name)):
            continue
        if year is not None and int(year_dir.name) != year:
            continue
        for day_dir in sorted(year_dir.iterdir()):
            match = DAY_PATTERN.match(day_dir.name)
            if not (day_dir.is_dir() and match):
                continue
            if day is not None and int(match.group(1)) != day:
                continue
            targets.append(Target(f"{year_dir.name} day {match.group(1)}", day_dir))
    return targets


def parse_junit(path: Path) -> tuple[int, int, int, int]:
    """Return (passed, failed, errors, skipped) counts from a JUnit XML report."""
    try:
        root = ET.parse(path).getroot()
    except (ET.ParseError, FileNotFoundError):
        return 0, 0, 0, 0
    suites = [root] if root.tag == "testsuite" else root.findall("testsuite")
    tests = failed = errors = skipped = 0
    for suite in suites:
        tests += int(suite.get("tests", 0))
        failed += int(suite.get("failures", 0))
        errors += int(suite.get("errors", 0))
        skipped += int(suite.get("skipped", 0))
    return tests - failed - errors - skipped, failed, errors, skipped


def run_target(target: Target, pytest_args: list[str], color: bool) -> Result:
    """Run pytest for one target in a separate process and summarize the outcome."""
    if not target.has_tests:
        return Result(target, "NO TESTS")

    with tempfile.TemporaryDirectory() as tmp:
        report = Path(tmp) / "report.xml"
        command = [
            sys.executable,
            "-m",
            "pytest",
            str(target.path.relative_to(ROOT)),
            f"--junitxml={report}",
            "-p",
            "no:cacheprovider",  # avoid parallel writes to .pytest_cache
            f"--color={'yes' if color else 'no'}",
            *pytest_args,
        ]
        proc = subprocess.run(
            command,
            cwd=ROOT,
            capture_output=True,
            text=True,
            env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
        )
        passed, failed, errors, skipped = parse_junit(report)

    output = "".join(
        line
        for line in (proc.stdout + proc.stderr).splitlines(keepends=True)
        if "generated xml file" not in line
    )
    if proc.returncode == 0:
        status = "SKIP" if passed == 0 and skipped > 0 else "PASS"
    elif proc.returncode == PYTEST_NO_TESTS:
        status = "NO TESTS"
    elif failed:
        status = "FAIL"
    else:
        # Collection/import errors, usage errors, or an internal pytest error.
        status = "ERROR"
    return Result(target, status, passed, failed, errors, skipped, output)


def format_counts(result: Result) -> str:
    parts = [
        f"{count} {name}"
        for count, name in (
            (result.passed, "passed"),
            (result.failed, "failed"),
            (result.errors, "errors"),
            (result.skipped, "skipped"),
        )
        if count
    ]
    return ", ".join(parts)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run tests for all Advent of Code days.",
        epilog="Arguments after '--' are passed through to pytest.",
    )
    parser.add_argument("year", nargs="?", type=int, help="Only test this year")
    parser.add_argument("day", nargs="?", type=int, help="Only test this day (requires year)")
    parser.add_argument(
        "--framework",
        action="store_true",
        help="Also run the shared aoclib tests in tests/",
    )
    parser.add_argument(
        "-j",
        "--jobs",
        type=int,
        default=os.cpu_count() or 1,
        help="Number of days to test in parallel (default: CPU count)",
    )
    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="Show pytest output for every day, not just failures",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    pytest_args: list[str] = []
    if "--" in argv:
        split = argv.index("--")
        argv, pytest_args = argv[:split], argv[split + 1 :]

    parser = build_parser()
    args = parser.parse_args(argv)
    if args.jobs < 1:
        parser.error("--jobs must be at least 1")

    try:
        import pytest  # noqa: F401
    except ImportError:
        parser.error(
            f"pytest is not installed for {sys.executable}. "
            "Run 'make setup' and use .venv/bin/python."
        )

    targets = discover_days(args.year, args.day)
    if args.framework:
        targets.insert(0, Target("framework", ROOT / "tests"))
    if not targets:
        scope = " ".join(str(v) for v in (args.year, args.day) if v is not None)
        print(f"No day directories found{' for ' + scope if scope else ''}.")
        return 1

    color = sys.stdout.isatty() and "NO_COLOR" not in os.environ
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        results = list(pool.map(lambda t: run_target(t, pytest_args, color), targets))

    for result in results:
        if result.output and (args.verbose or not result.ok):
            print(f"{'=' * 20} {result.target.label} {'=' * 20}")
            print(result.output.rstrip())
            print()

    width = max(len(result.target.label) for result in results)
    print("Summary")
    for result in results:
        counts = format_counts(result)
        line = f"  {result.target.label:<{width}}  {result.status:<8}"
        print(f"{line}  {counts}".rstrip())

    failures = [result for result in results if not result.ok]
    total = len(results)
    if failures:
        print(f"\n{len(failures)} of {total} targets failed.")
        return 1
    print(f"\nAll {total} targets OK.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
