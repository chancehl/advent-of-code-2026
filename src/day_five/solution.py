from collections import deque
from itertools import product

from src.common.inputs import get_input
from src.day_five.instruction import Instruction, InstructionType


def parse_instructions(line: str) -> list[Instruction]:
    return [Instruction(i) for i in line.split(" ")]


def evaluate_instruction(i: list[Instruction]) -> int:
    current = 0
    for operation in i:
        current = press(current, operation)
    return current


def press(v: int, i: Instruction) -> int:
    current = str(v)
    if i.type == InstructionType.APPEND and v == 0:
        current = f"{i.operands[0]}"
    elif i.type == InstructionType.APPEND:
        current = f"{current}{i.operands[0]}"
    elif i.type == InstructionType.MULTIPLY:
        current = str(int(current) * int(i.operands[0]))  # type: ignore
    elif i.type == InstructionType.DIVIDE:
        current = str(int(current) // int(i.operands[0]))  # type: ignore
    elif i.type == InstructionType.REPLACE_ALL:
        current = current.replace(str(i.operands[0]), str(i.operands[1]))
    elif i.type == InstructionType.BACKSPACE:
        current_len = len(current)
        if current_len == 1:
            current = 0
        else:
            current = current[:-1]
    elif i.type == InstructionType.OCTAL:
        current = f"{int(current):o}"
    return int(current)


def part_one(input: str) -> int:
    instructions = parse_instructions(input)
    possible_orders = []
    values = set()

    for i in range(1, 4):
        possible_orders.extend(product(instructions, repeat=i))

    for order in possible_orders:
        current = evaluate_instruction(order)
        values.add(current)

    return sum(values)


def part_two(input: str) -> int:
    instructions = parse_instructions(input)

    visited = set()

    def bfs(n: int):
        queue = deque([n])

        while queue:
            current = queue.popleft()
            neighbors = [press(current, button) for button in instructions]

            for neighbor in neighbors:
                if neighbor not in visited and neighbor <= 9999:
                    queue.append(neighbor)
                    visited.add(neighbor)

    bfs(0)

    return sum(visited)


if __name__ == "__main__":
    input = get_input("./src/day_five/input.txt")

    print(part_one(input))
    print(part_two(input))
