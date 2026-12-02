class LinkedListNode[T]:
    val: T
    next: LinkedListNode[T] | None

    def __init__(self, val: T, next: LinkedListNode[T] | None = None) -> None:
        self.val = val
        self.next = next

    def __repr__(self) -> str:
        out = ""
        curr = self
        while curr.next:
            out += f"{curr.val} -> "
            curr = curr.next
        out += str(curr.val)
        return out

    @staticmethod
    def from_list[U](l: list[U], ouroboros: bool = False) -> LinkedListNode[U]:
        """Creates a linked list from a list

        Args:
            l: the list
            ouroboros: whether or not the tail of the linked list should point back at the head (note: this will make the loop cyclic and non-terminating)
        """
        n = len(l)

        if n == 0:
            raise ValueError(
                "Cannot create an instance of LinkedListNode from an empty list"
            )

        head = LinkedListNode(l[0])
        tail = head

        for i in range(1, n):
            tail.next = LinkedListNode(l[i])
            tail = tail.next

        if ouroboros:
            tail.next = head

        return head
