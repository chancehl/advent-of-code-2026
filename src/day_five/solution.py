from itertools import product

from src.common.inputs import get_input
from src.day_five.instruction import Instruction, InstructionType


def parse_instructions(line: str) -> list[Instruction]:
    return [Instruction(i) for i in line.split(" ")]


def evaluate_instruction(i: list[Instruction]) -> int:
    current = "0"
    for operation in i:
        if operation.type == InstructionType.APPEND and current == "0":
            current = f"{operation.operands[0]}"
        elif operation.type == InstructionType.APPEND:
            current = f"{current}{operation.operands[0]}"
        elif operation.type == InstructionType.MULTIPLY:
            current = str(int(current) * int(operation.operands[0]))  # type: ignore
        elif operation.type == InstructionType.DIVIDE:
            current = str(int(current) // int(operation.operands[0]))  # type: ignore
        elif operation.type == InstructionType.REPLACE_ALL:
            current = current.replace(
                str(operation.operands[0]), str(operation.operands[1])
            )
        elif operation.type == InstructionType.BACKSPACE and current == "0":
            current = "0"
        elif operation.type == InstructionType.BACKSPACE:
            current_len = len(current)
            if current_len == 1:
                current = current[0]
            else:
                current = current[:-1]
        elif operation.type == InstructionType.OCTAL:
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
    return -1


if __name__ == "__main__":
    input = get_input("./src/day_five/example.txt")

    print(part_one(input))
    print(part_two(input))
