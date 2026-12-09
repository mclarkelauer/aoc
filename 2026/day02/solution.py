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
        location = 0
        if r > 0:
            location += 6*r
        if v > 0:
            while self.waypoints[location % len(self.waypoints)] != 'v':        
                location += 1
            location += 6*v
        if b > 0:
            while self.waypoints[location % len(self.waypoints)] != 'b':        
                location += 1
            location += 6*b
        
        if g > 0:
            while self.waypoints[location % len(self.waypoints)] != 'g':        
                location += 1
            location += 6*g
        if y > 0:
            while self.waypoints[location % len(self.waypoints)] != 'y':        
                location += 1
            location += 6*y
        if o > 0:
            while self.waypoints[location % len(self.waypoints)] != 'o':        
                location += 1
            location += 6*o

        return location


if __name__ == "__main__":
    raise SystemExit(Day02().run())
