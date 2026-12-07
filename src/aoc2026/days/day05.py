import re
from typing import NamedTuple


class Button(NamedTuple):
    op: str
    arg: str = ""
    replacement: str = ""

    @classmethod
    def parse(cls, token: str) -> Button:
        if token in ("oct", "bksp"):
            return cls(token)
        if "->" in token:
            old, new = token.split("->")
            return cls("replace", old, new)
        if token[0] in "*/":
            return cls(token[0], token[1:])
        return cls("append", token)

    def press(self, s: str) -> str:
        match self.op:
            case "append":
                result = s + self.arg
            case "*":
                result = str(int(s) * int(self.arg))
            case "/":
                result = str(int(s) // int(self.arg))
            case "replace":
                result = s.replace(self.arg, self.replacement)
            case "oct":
                result = oct(int(s))[2:]
            case "bksp":
                result = s[:-1]
            case _:
                raise ValueError(f"Unknown button: {self}")
        return str(int(result or "0"))


def reachable(
    data: str, presses: int | None = None, max_digits: int | None = None
) -> set[int]:

    buttons = [Button.parse(t) for t in re.findall(r"\[([^\]]+)\]", data)]

    def press(button: Button, s: str) -> str:
        result = button.press(s)
        return s if max_digits is not None and len(result) > max_digits else result

    seen = {"0"}
    frontier = {"0"}
    while frontier and presses != 0:
        frontier = {press(b, s) for s in frontier for b in buttons} - seen
        seen |= frontier
        if presses is not None:
            presses -= 1
    return {int(s) for s in seen}


def part1(data: str) -> int:
    return sum(reachable(data, presses=3))


def part2(data: str) -> int:
    return sum(reachable(data, max_digits=4))
