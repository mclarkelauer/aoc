"""Advent of Code 2026, Day 03."""

from __future__ import annotations

from aoclib import AocDay
from collections import namedtuple


class Day03(AocDay):
    def __init__(self) -> None:
        super().__init__(year=int("2026"), day=int("03"), source_file=__file__)

    def solve_part1(self, data: str) -> object:
        # TODO: implement part 1
        lines = data.strip().splitlines()
        grid = [list(line) for line in lines]
        location = (0, 0)
        squares = 0
        while location[0] < len(grid):
            while location[1] < len(grid[0]):
                if grid[location[0]][location[1]] == "#":
                    # found a corner. find all potential corners in the same row
                    for col in range(location[1] + 1, len(grid[0])):
                        if grid[location[0]][col] == "#":
                            # found a potential corner. check if the other two corners exist
                            # bounds check and then check if corners exist
                            if (
                                location[0] + (col - location[1]) < len(grid)
                                and grid[location[0] + (col - location[1])][location[1]] == "#"
                                and grid[location[0] + (col - location[1])][col] == "#"
                            ):
                                squares += 1
                location = (location[0], location[1] + 1)
            location = (location[0] + 1, 0)
        return squares
    

    def solve_part2(self, data: str) -> object:
        lines = data.strip().splitlines()
        grid = [list(line) for line in lines]
        c = 0
        r = 0
        squares = 0
        shifts = namedtuple("shifts", ["x", "y"])
        while r < len(grid):
            while c < len(grid[0]):
                # find every '#' that is below and to the right of the current location
                if grid[r][c] == "#":
                    for row in range(r + 1, len(grid)):
                        for col in range(c + 1, len(grid[0])):
                            if grid[row][col] == "#":
                                # found a potential corner. check if the other two corners exist
                                dc = col - c
                                dr = row - r
                                try: 
                                    if (
                                        grid[r + dc][c - dr] == "#" and
                                        grid[row - dc][col + dr] == "#"
                                    ):
                                        squares += 1
                                except IndexError:
                                    pass
                c += 1
            r += 1
        return squares


if __name__ == "__main__":
    raise SystemExit(Day03().run())
