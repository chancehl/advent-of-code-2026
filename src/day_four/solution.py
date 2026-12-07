from src.common.inputs import get_input


def compute_shortest_instruction(barcode: str) -> int:
    candidate_length = 1
    barcode_length = len(barcode)
    while candidate_length < barcode_length + 1:
        colors = {}
        for i in range(barcode_length):
            if barcode[i] == "?":
                continue
            slot = i % candidate_length
            if slot not in colors:
                colors[slot] = barcode[i]
            elif colors[slot] != barcode[i]:
                break
        else:
            return candidate_length
        candidate_length += 1
    return barcode_length


def part_one(input: str) -> int:
    instructions = 0
    for barcode in input.splitlines():
        instructions += compute_shortest_instruction(barcode)
    return instructions


def part_two(input: str) -> int:
    return compute_shortest_instruction(input.replace("\n", ""))


if __name__ == "__main__":
    input = get_input("./src/day_four/input.txt")

    print(part_one(input))
    print(part_two(input))
