"""Tests for Advent of Code YYYY, Day NN."""

import pytest

from .solution import DayNN

pytestmark = pytest.mark.skip(reason="Puzzle solution not implemented")


def test_part1_example() -> None:
    day = DayNN()
    assert day.solve_part1("example input") == 0


def test_part2_example() -> None:
    day = DayNN()
    assert day.solve_part2("example input") == 0
