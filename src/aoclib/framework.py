"""Base framework for running one Advent of Code day's solutions."""

from __future__ import annotations

import argparse
from abc import ABC, abstractmethod
from collections.abc import Sequence
from pathlib import Path

from .logging import configure_logging, get_logger


class AocDay(ABC):
    """Base class for a two-part Advent of Code day."""

    def __init__(
        self,
        year: int,
        day: int,
        *,
        source_file: str | Path | None = None,
        input_name: str = "input.txt",
    ) -> None:
        self.year = year
        self.day = day
        self.input_name = input_name
        self.source_dir = (
            Path(source_file).resolve().parent
            if source_file is not None
            else Path.cwd()
        )
        self.logger = get_logger(f"{year}.day{day:02d}")

    @property
    def default_input(self) -> Path:
        return self.source_dir / self.input_name

    @abstractmethod
    def solve_part1(self, data: str) -> object:
        """Solve part 1 and return a printable value."""

    @abstractmethod
    def solve_part2(self, data: str) -> object:
        """Solve part 2 and return a printable value."""

    def build_parser(self) -> argparse.ArgumentParser:
        parser = argparse.ArgumentParser(
            description=f"Advent of Code {self.year}, Day {self.day}"
        )
        parser.add_argument("part", nargs="?", type=int, choices=(1, 2), default=1)
        parser.add_argument("-i", "--input", type=Path, help="Input file")
        parser.add_argument("-o", "--output", type=Path,
                            help="Output file; omit or use '-' for stdout")
        parser.add_argument(
            "--log-level",
            default="INFO",
            choices=("DEBUG", "INFO", "WARNING", "ERROR"),
        )
        return parser

    def run(self, argv: Sequence[str] | None = None) -> int:
        args = self.build_parser().parse_args(argv)
        configure_logging(args.log_level)

        input_path = args.input or self.default_input
        output_path = args.output

        self.logger.info("Reading input from %s", input_path)
        data = input_path.read_text(encoding="utf-8")

        solver = self.solve_part1 if args.part == 1 else self.solve_part2
        self.logger.info("Solving part %d", args.part)
        result = solver(data)
        text = str(result)

        if output_path is None or str(output_path) == "-":
            print(text)
        else:
            output_path.parent.mkdir(parents=True, exist_ok=True)
            output_path.write_text(text + "\n", encoding="utf-8")
            self.logger.info("Wrote result to %s", output_path)

        return 0
