"""Shared framework and utilities for Advent of Code solutions."""

from .framework import AocDay
from .logging import configure_logging, get_logger
from .utils import read_lines, read_text

__all__ = ["AocDay", "configure_logging", "get_logger", "read_lines", "read_text"]
