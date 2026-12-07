from collections import deque
from collections.abc import Callable
from math import isqrt

Graph = dict[str, set[str]]


def build_graph(data: str) -> Graph:
    graph: Graph = {}
    for line in data.splitlines():
        node, targets = line.split("-")
        for target in targets.split(","):
            graph.setdefault(node, set()).add(target)
            graph.setdefault(target, set()).add(node)
    return graph


def distances(graph: Graph, start: str) -> dict[str, int]:
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbour in graph[node]:
            if neighbour not in dist:
                dist[neighbour] = dist[node] + 1
                queue.append(neighbour)
    return dist


# Anchors defined by the puzzle text
ANCHORS = {"1": 47 + 30j, "2": 29 + 59j, "3": 56 + 35j}


def grid_coordinates(graph: Graph) -> dict[str, complex]:
    n = isqrt(len(graph))
    corners = [node for node, links in graph.items() if len(links) == 2]
    from_corner = distances(graph, corners[0])
    adjacent_corner = next(c for c in corners if from_corner[c] == n - 1)
    from_adjacent = distances(graph, adjacent_corner)

    def place(node: str) -> complex:
        col = (from_corner[node] - from_adjacent[node] + n - 1) // 2
        return complex(from_corner[node] - col, col)

    return {node: place(node) for node in graph}


def fit_to_anchors(
    grid: dict[str, complex], anchors: dict[str, complex]
) -> dict[str, complex] | None:
    """Rotate, scale and shift the grid so the anchors land on their targets."""
    (a, target_a), (b, target_b), (c, target_c) = anchors.items()
    z = (target_b - target_a) / (grid[b] - grid[a])
    origin = target_a - z * grid[a]
    placed = {node: origin + z * g for node, g in grid.items()}
    return placed if abs(placed[c] - target_c) < 1e-6 else None


def orient(
    coordinates: dict[str, complex], anchors: dict[str, complex]
) -> dict[str, complex]:

    flips: tuple[Callable[[complex], complex], ...] = (
        lambda g: g,
        lambda g: g.conjugate(),
    )
    for flip in flips:
        flipped = {node: flip(g) for node, g in coordinates.items()}
        if placed := fit_to_anchors(flipped, anchors):
            return placed
    raise ValueError("No orientation matches the anchors")


def part1(data: str) -> int:
    coordinates = grid_coordinates(build_graph(data))
    m = (isqrt(len(coordinates)) - 1) // 2
    return int(next(node for node, pos in coordinates.items() if pos == complex(m, m)))


def part2(data: str) -> str:
    oriented = orient(grid_coordinates(build_graph(data)), ANCHORS)
    point = oriented["2026"]
    return f"{round(point.real)},{round(point.imag)}"
