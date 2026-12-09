from pathlib import Path

from aoclib import AocDay


class DemoDay(AocDay):
    def solve_part1(self, data: str) -> object:
        return data.strip()

    def solve_part2(self, data: str) -> object:
        return len(data)


def test_part1_writes_stdout(capsys, tmp_path: Path) -> None:
    input_path = tmp_path / "input.txt"
    input_path.write_text("answer\n", encoding="utf-8")

    day = DemoDay(2026, 1)
    assert day.run(["1", "--input", str(input_path)]) == 0
    assert capsys.readouterr().out == "answer\n"


def test_part2_writes_output_file(tmp_path: Path) -> None:
    input_path = tmp_path / "input.txt"
    input_path.write_text("abc", encoding="utf-8")
    output_path = tmp_path / "answer.txt"

    day = DemoDay(2026, 1)
    assert day.run(["2", "--input", str(input_path), "--output", str(output_path)]) == 0
    assert output_path.read_text(encoding="utf-8") == "3\n"
