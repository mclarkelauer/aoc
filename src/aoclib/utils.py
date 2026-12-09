"""Small reusable input helpers."""

from pathlib import Path


def read_text(path: str | Path) -> str:
    """Read an input file exactly, preserving its contents for parsing."""
    return Path(path).read_text(encoding="utf-8")


def read_lines(path: str | Path, *, strip: bool = True) -> list[str]:
    """Read an input file as a list of lines."""
    lines = read_text(path).splitlines()
    return [line.strip() for line in lines] if strip else lines
