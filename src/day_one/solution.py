import heapq
from collections import Counter


def get_input() -> str:
    with open("src/day_one/input.txt", "r", encoding="utf-8") as f:
        return f.read()


def parse_ids(input: str) -> list[int]:
    return [int(n) for n in input.splitlines()]


def part_one(input: str) -> int:
    ids = parse_ids(input)
    counts = Counter(ids)

    pq = []
    for id, count in counts.items():
        heapq.heappush_max(pq, (count, id))

    acc = 1
    for _ in range(3):
        _, id = heapq.heappop_max(pq)
        acc *= id

    return acc


def part_two(input: str) -> int:
    ids = parse_ids(input)
    counts = Counter(ids)

    pq = []
    for id, count in counts.items():
        heapq.heappush(pq, (count, id))

    acc = 1
    for _ in range(3):
        _, id = heapq.heappop(pq)
        acc *= id

    return acc


if __name__ == "__main__":
    input = get_input()

    print(part_one(input))
    print(part_two(input))
