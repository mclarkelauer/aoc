"""Advent of Code 2026, Day 04."""

from __future__ import annotations

from aoclib import AocDay


def is_valid(substring: str, full_string: str) -> bool:
    if not substring:
        return False
    for i, char in enumerate(full_string):
        if char != "?" and char != substring[i % len(substring)]:
            return False
    return True

class Day04(AocDay):
    def __init__(self) -> None:
        super().__init__(year=int("2026"), day=int("04"), source_file=__file__)
        self.possible_chars: tuple[str, ...] = ('r', 'o', 'y', 'g', 'b', 'v')

    def score_string(self, data: str) -> int:
        for i in range(1, len(data)+1):
            substring = data[:i]
            if substring == data:
                return len(data)
            if is_valid(substring, data):
                return len(substring)
        raise Exception("This should never happen")

    def generate_all_possible_strings(self, data: str) -> list[str]:
        # Replace each '?' with the next possible character and build prefixes.
        if len(data) == 0:
            # base case: return a list with an empty string
            return [""]
        elif data[len(data) - 1] == "?":
            suffix = self.generate_all_possible_strings(data[:-1])
            return [prefix + char for char in self.possible_chars for prefix in suffix]
        else:
            suffix = self.generate_all_possible_strings(data[:-1])
            return [prefix + data[len(data) - 1] for prefix in suffix]
        raise Exception("This should never happen")

    def solve_part1(self, data: str) -> int:
        # TODO: implement part 1
        count: int = 0
        instructions: int = 0
        for line in data.splitlines():
            count += 1
            print(f"Processing line {count}: {line}")
            # generate all possible strings
            stripped_string = line.rstrip("?")
            if len(stripped_string) == 0:
                instructions += 1
                continue    
            all_strings = self.generate_all_possible_strings(stripped_string)
            all_scores = [self.score_string(s) for s in all_strings]
            instructions += min(all_scores)
        return instructions

    def solve_part2(self, data: str) -> int:
        full_string = "".join(data.splitlines())
        return self.shortest_repeating_prefix(full_string)

    def shortest_repeating_prefix(self, data: str) -> int:
        """Find the shortest period without expanding wildcard combinations."""
        if not data:
            return 0

        for period in range(1, len(data) + 1):
            required: dict[int, str] = {}

            for position, char in enumerate(data):
                if char == "?":
                    continue

                residue = position % period
                previous = required.get(residue)
                if previous is not None and previous != char:
                    break
                required[residue] = char
            else:
                return period

        return len(data)

        # find shortest matching substring




if __name__ == "__main__":
    raise SystemExit(Day04().run())
