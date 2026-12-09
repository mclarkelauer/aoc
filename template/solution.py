"""Advent of Code YYYY, Day NN."""

from __future__ import annotations

from aoclib import AocDay


class DayNN(AocDay):
    def __init__(self) -> None:
        super().__init__(year=int("YYYY"), day=int("NN"), source_file=__file__)

    def solve_part1(self, data: str) -> object:
        # TODO: implement part 1
        raise NotImplementedError("Part 1 is not implemented")

    def solve_part2(self, data: str) -> object:
        # TODO: implement part 2
        raise NotImplementedError("Part 2 is not implemented")


if __name__ == "__main__":
    raise SystemExit(DayNN().run())
