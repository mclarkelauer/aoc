from pathlib import Path

from aoclib import AocDay
from aoclib.cli import load_day, new_day, run_problem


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
    assert (tmp_path / "2026" / "__init__.py").exists()


def test_new_day_uses_explicit_root(tmp_path: Path, monkeypatch) -> None:
    monkeypatch.chdir(tmp_path)
    root = tmp_path / "workspace"
    template = root / "template"
    template.mkdir(parents=True)
    (template / "solution.py").write_text("DayNN", encoding="utf-8")
    (template / "test_solution.py").write_text("DayNN", encoding="utf-8")

    assert new_day(["2027", "1"], root=root) == 0

    assert (root / "2027" / "day01" / "solution.py").read_text(encoding="utf-8") == "Day01"
    assert not (tmp_path / "2027").exists()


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


def write_day(root: Path, part2: str = "return len(data)") -> Path:
    day_dir = root / "2026" / "day08"
    day_dir.mkdir(parents=True)
    (day_dir / "solution.py").write_text(
        "from aoclib import AocDay\n"
        "class Day08(AocDay):\n"
        "    def __init__(self): super().__init__(2026, 8, source_file=__file__)\n"
        "    def solve_part1(self, data): return data.strip()\n"
        f"    def solve_part2(self, data): {part2}\n",
        encoding="utf-8",
    )
    (day_dir / "input.txt").write_text("abc\n", encoding="utf-8")
    return day_dir


def test_run_problem_single_part(tmp_path: Path, capsys) -> None:
    write_day(tmp_path)
    assert run_problem(["2026", "8", "1"], root=tmp_path) == 0
    assert capsys.readouterr().out == "abc\n"


def test_run_problem_both_parts(tmp_path: Path, capsys) -> None:
    write_day(tmp_path)
    assert run_problem(["2026", "8"], root=tmp_path) == 0
    assert capsys.readouterr().out == "Part 1: abc\nPart 2: 4\n"


def test_run_problem_both_parts_to_file(tmp_path: Path) -> None:
    write_day(tmp_path, part2='raise NotImplementedError("todo")')
    output = tmp_path / "out" / "answers.txt"
    assert run_problem(["2026", "8", "-o", str(output)], root=tmp_path) == 0
    assert output.read_text(encoding="utf-8") == "Part 1: abc\nPart 2: not implemented\n"
