"""Tests for Advent of Code 2026, Day 07."""

import pytest

from .solution import Day07

pytestmark = pytest.mark.skip(reason="Puzzle solution not implemented")


def test_part1_example() -> None:
    day = Day07()
    assert day.solve_part1("example input") == 0


def test_part2_example() -> None:
    day = Day07()
    assert day.solve_part2("example input") == 0
