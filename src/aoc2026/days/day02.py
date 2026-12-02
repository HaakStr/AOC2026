from itertools import pairwise

COLORS = "roygbv"  # Red, Orange, Yellow, Green, Blue, Violet


def distance(position: int, target: int) -> int:
    return (target - position) % len(COLORS) or len(COLORS)


def part1(data: str) -> int:
    """
    Calculate the total distance for the sequence of colors in the input data.
    The distance is measured as the number of steps needed to move from one color
    to the next in the circular color sequence defined by COLORS.
    """

    return sum(
        distance(a, b) for a, b in pairwise([0, *map(COLORS.index, data.strip())])
    )


def part2(data: str) -> int:
    """
    The best order is by starting with all red due to it being the first color,
    then reversing the rest of the colors for optimal distance calculation.
    """

    return part1("".join(c * data.count(c) for c in COLORS[:1] + COLORS[1:][::-1]))
