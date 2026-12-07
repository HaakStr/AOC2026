def min_instructions(barcode: str) -> int:
    """Smallest period p such that all known colors sharing i % p agree."""
    return next(
        p
        for p in range(1, len(barcode) + 1)
        if all(len({c for c in barcode[s::p] if c != "?"}) <= 1 for s in range(p))
    )


def part1(data: str) -> int:
    return sum(min_instructions(line) for line in data.split())


def part2(data: str) -> int:
    return min_instructions("".join(data.split()))
