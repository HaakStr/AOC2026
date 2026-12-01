# Advent of Code 2026

Python 3.15.2, managed with [uv](https://docs.astral.sh/uv/).

## Usage

```
uv sync
uv run aoc2026 new 1     # scaffold src/aoc2026/days/day01.py + inputs/day01.txt
uv run aoc2026 1         # run day 1 against inputs/day01.txt
```

Puzzle inputs live in `inputs/` and are gitignored.
Each day module exposes `part1(data: str)` and `part2(data: str)`.
