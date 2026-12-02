from src.common.linked_list import LinkedListNode

"""Hardcoded robot path (r -> o -> y -> g -> b -> v)"""
ROBOT_PATH = LinkedListNode("r")
ROBOT_PATH.next = LinkedListNode(
    "o",
    next=LinkedListNode(
        "y",
        next=LinkedListNode(
            "g",
            LinkedListNode("b", next=LinkedListNode("v", next=ROBOT_PATH)),
        ),
    ),
)


def get_input() -> str:
    with open("src/day_two/input.txt", "r", encoding="utf-8") as f:
        return f.read()


def calculate_path_distance(program: str) -> int:
    """Calculates the traversal path distance for a given program"""
    curr = ROBOT_PATH
    total = 0

    for instruction in program:
        dist = 0
        if curr and curr.val == instruction:
            dist += 1
            curr = curr.next
        while curr is not None and curr.val != instruction:
            dist += 1
            curr = curr.next
        total += dist

    return total


def compute_distance(a: str, b: str) -> int:
    """Computes the distance between two nodes in our linked list"""
    curr = ROBOT_PATH
    dist = 0

    # get us to the correct starting posn (a) in our linked list
    while curr is not None and curr.val != a:
        curr = curr.next

    if curr and curr.val == b:
        curr = curr.next
        dist += 1
    while curr is not None and curr.val != b:
        curr = curr.next
        dist += 1

    return dist


def find_farthest_choice(starting_posn: str, choices: list[str]) -> str:
    """Finds the farthest possible choice given a specific starting position"""
    farthest = (0, starting_posn)

    for choice in choices:
        dist = compute_distance(starting_posn, choice)
        if dist > farthest[0]:
            farthest = (dist, choice)

    return farthest[1]


def find_maximally_distant_program(original: str) -> str:
    """This is a greedy algorithm that always just picks the farthest valid choice"""
    program = []
    curr = "r"
    while len(original) > 0:
        farthest = find_farthest_choice(curr, list(original))
        program.append(farthest)
        curr = farthest
        original = original.replace(farthest, "", 1)
    return "".join(program)


def part_one(input: str) -> int:
    dist = calculate_path_distance(input)
    return dist


def part_two(input: str) -> int:
    program = find_maximally_distant_program(input)
    dist = calculate_path_distance(program)
    return dist


if __name__ == "__main__":
    input = get_input()

    print(part_one(input))
    print(part_two(input))
