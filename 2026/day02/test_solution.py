"""Tests for Advent of Code 2026, Day 02."""

from .solution import Day02


def test_part1_example() -> None:
    day = Day02()
    assert day.solve_part1("roygbv") == 11
    assert day.solve_part1("vbgyor") == 30
    assert day.solve_part1("vvvvvv") == 35


def test_part2_example() -> None:
    day = Day02()
    assert day.solve_part2("vrvbvg") == 33
    assert day.solve_part2("groovyyoyo") == 55
    assert day.solve_part2("roygbvroygbvro") == 103

