"""Tests for Advent of Code 2026, Day 03."""

import pytest

from .solution import Day03

pytestmark = pytest.mark.skip(reason="Puzzle solution not implemented")


def test_part1_example() -> None:
    day = Day03()
    assert day.solve_part1(
"""
#..#
.##.
.##.
#..#
"""
    ) == 2


def test_part2_example() -> None:
    day = Day03()
    assert day.solve_part2(
"""
#######
#######
#######
#######
#######
#######
#######
""") == 196