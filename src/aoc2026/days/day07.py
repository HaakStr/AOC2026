import re
from fractions import Fraction

Coefficients = dict[str, Fraction]
IS_AT = re.compile(r"(\w+) is at (-?\d+),(-?\d+)")
IS_FROM = re.compile(r"(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)")
IS_BETWEEN = re.compile(r"(\w+) is between (\w+) and (\w+)")


def parse_equations(data: str):
    for line in data.splitlines():
        if m := IS_AT.fullmatch(line):
            name, x, y = m.groups()
            yield {name: 1}, (int(x), int(y))
        elif m := IS_FROM.fullmatch(line):
            name, dx, dy, origin = m.groups()
            yield {name: 1, origin: -1}, (int(dx), int(dy))
        elif m := IS_BETWEEN.fullmatch(line):
            name, a, b = m.groups()
            yield {name: 2, a: -1, b: -1}, (0, 0)


class Solver:
    def __init__(self):
        self.pivots: dict[str, tuple[Coefficients, Fraction]] = {}

    def reduce(self, coeffs: Coefficients, const: Fraction):
        while pivot := next((v for v in coeffs if v in self.pivots), None):
            factor = coeffs.pop(pivot)
            row, row_const = self.pivots[pivot]
            const -= factor * row_const
            for var, coef in row.items():
                coeffs[var] = coeffs.get(var, 0) - factor * coef
                if coeffs[var] == 0:
                    del coeffs[var]
        return coeffs, const

    def add(self, coeffs: dict[str, int], const: int):
        reduced, reduced_const = self.reduce(
            {var: Fraction(coef) for var, coef in coeffs.items()}, Fraction(const)
        )

        pivot = next(iter(reduced))
        scale = reduced.pop(pivot)
        self.pivots[pivot] = (
            {var: coef / scale for var, coef in reduced.items()},
            reduced_const / scale,
        )

    def value(self, name: str):
        return -self.reduce({name: Fraction(1)}, Fraction(0))[1]


def locate(data: str, name: str):
    solvers = (Solver(), Solver())
    for coeffs, constants in parse_equations(data):
        for solver, const in zip(solvers, constants):
            solver.add(coeffs, const)
    return ",".join(str(solver.value(name)) for solver in solvers)


def part1(data: str) -> str:
    return locate(data, "SHOVEL")


def part2(data: str) -> str:
    return locate(data, "X")
