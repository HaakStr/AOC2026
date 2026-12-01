from collections import Counter
from math import prod


def part1(data: str) -> int:
    return prod(
        val for val, _ in Counter(int(x) for x in data.splitlines()).most_common(3)
    )


def part2(data: str) -> int:
    return prod(
        val
        for val, _ in Counter(int(x) for x in data.splitlines()).most_common()[:-4:-1]
    )
