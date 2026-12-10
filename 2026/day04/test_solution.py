"""Tests for Advent of Code 2026, Day 04."""

from .solution import Day04


def test_part1_example() -> None:
    day = Day04()
    assert day.solve_part1("o??v???y") == 5
    assert day.solve_part1("??bg?v??") == 4


def test_part2_example() -> None:
    day = Day04()
    assert day.solve_part2("rrrr") == 1
    assert day.solve_part2("roygbv") == 6
    assert day.solve_part2("ro?gbv") == 6
    assert day.solve_part2("rg") == 2
    assert day.solve_part2("r?r?") == 1
