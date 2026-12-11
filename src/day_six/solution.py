from collections import deque

from src.common.inputs import get_input

type Graph = dict[int, list[int]]


def parse_input(input: str) -> Graph:
    graph = {}
    for line in input.splitlines():
        parts = line.split("-")
        key = int(parts[0])
        neighbors = [int(i) for i in parts[1].split(",")]
        if key not in graph:
            graph[key] = []
        for neighbor in neighbors:
            graph[key].append(neighbor)
            if neighbor not in graph:
                graph[neighbor] = [key]
            else:
                graph[neighbor].append(key)
    return graph


def find_corners(graph: Graph) -> list[int]:
    return list(filter(lambda k: len(graph[k]) == 2, graph))


def find_centers(graph: Graph) -> list[int]:
    return list(filter(lambda k: len(graph[k]) == 4, graph))


def find_distance(graph: Graph, a: int, b: int) -> int:
    queue = deque([a])

    visited = {}
    visited[a] = None

    while queue:
        current = queue.popleft()

        if current == b:
            path = []
            while current is not None:
                path.append(current)
                current = visited[current]
            return len(path)

        for neighbor in graph[current]:
            if neighbor not in visited:
                queue.append(neighbor)
                visited[neighbor] = current

    return -1


def part_one(input: str) -> int:
    graph = parse_input(input)

    corners = find_corners(graph)
    centers = find_centers(graph)

    for center in centers:
        distances = []
        for corner in corners:
            distance = find_distance(graph, corner, center)
            distances.append(distance)
        if all(d == distances[0] for d in distances):
            return center
    return -1


def part_two(input: str) -> int:
    return -1


if __name__ == "__main__":
    input = get_input("./src/day_six/input.txt")

    print(part_one(input))
    print(part_two(input))
