"""Advent of Code 2026, Day 05."""

from __future__ import annotations
from abc import abstractmethod

from aoclib import AocDay

from collections import deque

def decimal_to_octal(decimal: str) -> str:
    decimal = decimal.strip()
    if not decimal:
        raise ValueError("Input cannot be empty")
    if not decimal.isdigit():
        raise ValueError("Input must contain decimal digits")

    if decimal == "0":
        return "0"

    remainders = []

    while decimal != "0":
        decimal, remainder = divide_decimal_by_8(decimal)
        remainders.append(str(remainder))

    return "".join(reversed(remainders))


def divide_decimal_by_8(number: str) -> tuple[str, int]:
    quotient = []
    carry = 0

    for digit in number:
        value = carry * 10 + int(digit)
        quotient.append(str(value // 8))
        carry = value % 8

    return str(int("".join(quotient))), carry


class ActionType:
    APPEND = "append"
    MULTIPLY = "multiply"
    DIVIDE = "divide"
    REPLACE = "replace"
    OCTAL = "octal"
    BACKSPACE = "backspace"
class Button:
    def __init__(self, string):
        self.string = string
        self.action_type = None
        self.value = None
        self.parse()

    def action(self, input_string):
        
        if self.action_type == ActionType.APPEND:
            if input_string == "0":
                return self.value
            output = input_string + self.value
        if self.action_type == ActionType.MULTIPLY:
            output = str(int(input_string) * self.value)
        if self.action_type == ActionType.DIVIDE:
            output = str(int(input_string) // self.value)
        if self.action_type == ActionType.REPLACE:
            output = input_string.replace(self.value[0], self.value[1])
        if self.action_type == ActionType.OCTAL:
            output = decimal_to_octal(input_string)
        if self.action_type == ActionType.BACKSPACE:
            output = input_string[:-1]
            output = output if output else "0"
        if len(output) > 4:
            return input_string
        return output

    def parse(self):
        # parse button string
        # [A] appends A at right most position
        # [*A] multiplies by A
        # [/A] divides by A
        # [A->B] replaces A with B
        # [oct] converts to octal
        # [bksp] removes right most position
        action = self.string[1:-1]
        if action.startswith("*"):
            self.action_type = ActionType.MULTIPLY
            self.value = int(action[1:])
        elif action.startswith("/"):
            self.action_type = ActionType.DIVIDE
            self.value = int(action[1:])
        elif action.startswith("oct"):
            self.action_type = ActionType.OCTAL
        elif action.startswith("bksp"):
            self.action_type = ActionType.BACKSPACE
        elif "->" in action:
            self.action_type = ActionType.REPLACE
            self.value = action.split("->")
        else:
            self.action_type = ActionType.APPEND
            self.value = action

class Day05(AocDay):
    def __init__(self) -> None:
        super().__init__(year=int("2026"), day=int("05"), source_file=__file__)
        self.buttons = []

    def solve_part1(self, data: str) -> object:
        self.buttons = [Button(button) for button in data.split(" ")]

        reached = {0}
        states = {"0"}

        for _ in range(3):
            next_states = set()
            for display in states:
                for button in self.buttons:
                    next_display = button.action(display)
                    if next_display:
                        next_states.add(next_display)
                        reached.add(int(next_display))
            states = next_states

        return sum(reached)


    def solve_part2(self, data: str) -> object:
        # TODO: implement part 2
        self.buttons = [Button(button) for button in data.split(" ")]
   
        reached = {"0"}
        d = deque()

        d.append("0")
        while len(d) > 0:
            s = d.popleft()
            print(s)
            for b in self.buttons:
                o = b.action(s)
                if o not in reached:
                    reached.add(o)
                    d.append(o)
        print(reached)
        s = sum([int(r) for r in reached])
        return s



if __name__ == "__main__":
    raise SystemExit(Day05().run())
