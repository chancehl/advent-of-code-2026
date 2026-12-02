class LinkedListNode:
    val: str
    next: LinkedListNode | None

    def __init__(self, val: str, next: LinkedListNode | None = None) -> None:
        self.val = val
        self.next = next
