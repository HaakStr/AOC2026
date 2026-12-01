import importlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INPUT_DIR = ROOT / "inputs"

TEMPLATE = """def part1(data: str) -> int:
    raise NotImplementedError


def part2(data: str) -> int:
    raise NotImplementedError
"""


def read_input(day: int) -> str:
    return (INPUT_DIR / f"day{day:02}.txt").read_text()


def run(day: int) -> None:
    module = importlib.import_module(f"aoc2026.days.day{day:02}")
    data = read_input(day)
    print(f"Day {day} part 1: {module.part1(data)}")
    print(f"Day {day} part 2: {module.part2(data)}")


def new(day: int) -> None:
    path = Path(__file__).parent / "days" / f"day{day:02}.py"
    if path.exists():
        sys.exit(f"{path} already exists")
    path.write_text(TEMPLATE)
    (INPUT_DIR / f"day{day:02}.txt").touch()
    print(f"Created {path} and inputs/day{day:02}.txt")


def main() -> None:
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "new" and args[1].isdigit():
        new(int(args[1]))
    elif len(args) == 1 and args[0].isdigit():
        run(int(args[0]))
    else:
        sys.exit("usage: aoc2026 <day> | aoc2026 new <day>")
