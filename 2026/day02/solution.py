"""Advent of Code 2026, Day 02."""

from __future__ import annotations


from aoclib import AocDay


class Day02(AocDay):
    def __init__(self) -> None:
        super().__init__(year=int("2026"), day=int("02"), source_file=__file__)
        self.waypoints = ['r', 'o', 'y', 'g', 'b', 'v']


    def solve_part1(self, data: str) -> object:
        # TODO: implement part 1
        location = 0
        for n in data:
            location += 1
            while self.waypoints[location % len(self.waypoints)] != n:
                location +=1
        return location
    
    def solve_part2(self, data: str) -> object:
        # TODO: implement part 2
        r = data.count('r')
        o = data.count('o')
        y = data.count('y')
        g = data.count('g')
        b = data.count('b')
        v = data.count('v')

        sorted_data = r * 'r' + v*'v' + b*'b' + g*'g' + y*'y' + o*'o'
        location = 0
        for n in sorted_data:
            location += 1
            while self.waypoints[location % len(self.waypoints)] != n:
                location +=1
        return location


if __name__ == "__main__":
    raise SystemExit(Day02().run())
