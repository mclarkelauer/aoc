"""Tests for Advent of Code 2026, Day 05."""

from .solution import Day05, decimal_to_octal


def test_decimal_to_octal() -> None:
    assert decimal_to_octal("0") == "0"
    assert decimal_to_octal("64") == "100"
    assert decimal_to_octal("123") == "173"


def test_append_replaces_initial_zero() -> None:
    day = Day05()
    assert day.solve_part1("[7]") == 861


def test_repeated_button_presses_are_allowed() -> None:
    day = Day05()
    assert day.solve_part1("[bksp]") == 0


def test_two_buttons_include_multiple_sequences() -> None:
    day = Day05()
    assert day.solve_part1("[1] [2]") == 1401
