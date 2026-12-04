from itertools import combinations

from src.common.inputs import get_input

type Coordinate = tuple[int, int]
type Square = list[Coordinate]
type Grid = list[list[str]]


def parse_grid(input: str) -> Grid:
    grid = []
    lines = input.splitlines()

    for line in lines:
        grid.append(list(line))

    return grid


def is_square(grid: Grid, n: int, m: int, x: int, y: int, dist: int) -> bool:
    square = [(x, y), (x, y + dist), (x + dist, y), (x + dist, y + dist)]
    for corner_x, corner_y in square:
        if (
            corner_x >= n
            or corner_x < 0
            or corner_y >= m
            or corner_y < 0
            or grid[corner_x][corner_y] != "#"
        ):
            return False
    return True


def compute_opposite_side(
    a: Coordinate, b: Coordinate
) -> tuple[Coordinate, Coordinate]:
    return ((0, 0), (0, 0))


def part_one(input: str) -> int:
    grid = parse_grid(input)
    n = len(grid)
    m = len(grid[0])

    squares = 0

    for x in range(n):
        for y in range(m):
            if grid[x][y] == "#":
                for i in range(1, n):
                    if is_square(grid, n, m, x, y, i):
                        squares += 1

    return squares


def part_two(input: str) -> int:
    """WIP: This one is kicking my ass. I might come back to it."""
    grid = parse_grid(input)
    n = len(grid)
    m = len(grid[0])

    trees = set()

    for x in range(n):
        for y in range(m):
            if grid[x][y] == "#":
                trees.add((x, y))

    for a, b in combinations(trees, 2):
        opposite_side = compute_opposite_side(a, b)

    return -1


if __name__ == "__main__":
    input = get_input("src/day_three/example.txt")

    print(part_one(input))
    print(part_two(input))
