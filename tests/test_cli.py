from pathlib import Path

from aoclib import AocDay
from aoclib.cli import load_day, new_day


def test_new_day_creates_expected_files(tmp_path: Path, monkeypatch) -> None:
    monkeypatch.chdir(tmp_path)
    template = tmp_path / "template"
    template.mkdir()
    (template / "solution.py").write_text("YYYY NN DayNN", encoding="utf-8")
    (template / "test_solution.py").write_text("YYYY NN DayNN", encoding="utf-8")

    assert new_day(["2026", "8"]) == 0

    day_dir = tmp_path / "2026" / "day08"
    assert (day_dir / "solution.py").read_text(encoding="utf-8") == "2026 08 Day08"
    assert (day_dir / "test_solution.py").read_text(encoding="utf-8") == "2026 08 Day08"
    assert (day_dir / "__init__.py").exists()
    assert (day_dir / "input.txt").exists()


def test_load_day(tmp_path: Path) -> None:
    day_dir = tmp_path / "2026" / "day08"
    day_dir.mkdir(parents=True)
    (day_dir / "solution.py").write_text(
        "from aoclib import AocDay\n"
        "class Day08(AocDay):\n"
        "    def __init__(self): super().__init__(2026, 8, source_file=__file__)\n"
        "    def solve_part1(self, data): return 42\n"
        "    def solve_part2(self, data): return 84\n",
        encoding="utf-8",
    )

    day = load_day(2026, 8, root=tmp_path)
    assert isinstance(day, AocDay)
    assert day.solve_part1("input") == 42
    assert day.solve_part2("input") == 84
