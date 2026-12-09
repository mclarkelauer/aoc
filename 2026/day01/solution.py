"""Advent of Code 2026, Day 01."""

from __future__ import annotations

from aoclib import AocDay
import heapq

class Day01(AocDay):
    def __init__(self) -> None:
        super().__init__(year=int("2026"), day=int("01"), source_file=__file__)

    def solve_part1(self, data: str) -> object:
        numbers = {}
        for line in data.splitlines():
            num = int(line)
            if num in numbers:
                numbers[num] += 1
            else:
                numbers[num] = 1
        print(numbers)
        top_three = heapq.nlargest(3, numbers.items(), key=lambda item: item[1])

        return top_three[0][0] * top_three[1][0] * top_three[2][0]
            

    def solve_part2(self, data: str) -> object:
        # TODO: implement part 2
        numbers = {}
        for line in data.splitlines():
            num = int(line)
            if num in numbers:
                numbers[num] += 1
            else:
                numbers[num] = 1
        print(numbers)
        top_three = heapq.nsmallest(3, numbers.items(), key=lambda item: item[1])

        return top_three[0][0] * top_three[1][0] * top_three[2][0]


if __name__ == "__main__":
    raise SystemExit(Day01().run())
