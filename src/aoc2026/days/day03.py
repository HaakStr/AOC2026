def preprocess(data: str) -> set[complex]:
    """
    Convert input data into a set of points represented as complex numbers.

    Each '#' character in the input is converted to a complex number where the
    real part is the row index and the imaginary part is the column index.
    """
    return {
        complex(r, c)
        for r, line in enumerate(data.splitlines())
        for c, ch in enumerate(line)
        if ch == "#"
    }


def count_squares(points: set[complex], axis_aligned: bool = False) -> int:

    return sum(
        1
        for p in points  # All points as potential first corners of the square
        for q in points  # All points as potential second corners of the square
        if (v := q - p).real >= 1  # Has a positive horizontal component
        and v.imag >= 0  # Has a non-negative vertical component
        and (
            not axis_aligned or v.imag == 0
        )  # if axis_aligned, ensure edge is horizontal
        and (w := v * 1j)  # rotate edge vector 90 degrees counterclockwise
        and p + w in points  # Has third corner
        and q + w in points  # Has fourth corner
    )


def part1(data: str) -> int:
    """Count axis-aligned squares in the input data."""
    return count_squares(preprocess(data), axis_aligned=True)


def part2(data: str) -> int:
    """Count all squares in the input data, including non-axis-aligned ones."""
    return count_squares(preprocess(data))
