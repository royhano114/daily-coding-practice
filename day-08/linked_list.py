"""Day 8: linked list.

A singly linked list stores values in nodes, each pointing to the
next node. Inserting at the head is O(1); finding a value scans
from the head.

Usage: python3 day-08/linked_list.py
"""


class Node:
    """One node in a singly linked list."""

    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class LinkedList:
    """A singly linked list with head insertion and deletion."""

    def __init__(self):
        self.head = None

    def append(self, value) -> None:
        """Add *value* to the end of the list."""
        node = Node(value)
        if self.head is None:
            self.head = node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = node

    def prepend(self, value) -> None:
        """Add *value* to the front of the list."""
        self.head = Node(value, self.head)

    def find(self, value):
        """Return the first node holding *value*, or None."""
        current = self.head
        while current is not None:
            if current.value == value:
                return current
            current = current.next
        return None

    def delete(self, value) -> bool:
        """Delete the first node holding *value*. Return True if found."""
        current = self.head
        previous = None
        while current is not None:
            if current.value == value:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                return True
            previous, current = current, current.next
        return False

    def reverse(self) -> None:
        """Reverse the list in place."""
        previous = None
        current = self.head
        while current is not None:
            nxt = current.next
            current.next = previous
            previous, current = current, nxt
        self.head = previous

    def to_list(self) -> list:
        """Return the list values as a plain Python list."""
        values = []
        current = self.head
        while current is not None:
            values.append(current.value)
            current = current.next
        return values

    def __len__(self) -> int:
        return len(self.to_list())


def main() -> None:
    numbers = LinkedList()
    for value in (1, 2, 3):
        numbers.append(value)
    print(numbers.to_list())
    numbers.prepend(0)
    print(numbers.to_list())
    numbers.reverse()
    print(numbers.to_list())


if __name__ == "__main__":
    main()


# Self-tests.
ll = LinkedList()
assert ll.to_list() == []
assert len(ll) == 0
assert ll.find(1) is None
assert ll.delete(1) is False

ll.append(1)
ll.append(2)
ll.append(3)
assert ll.to_list() == [1, 2, 3]
assert len(ll) == 3
assert ll.find(2).value == 2
assert ll.find(9) is None

ll.prepend(0)
assert ll.to_list() == [0, 1, 2, 3]

assert ll.delete(2) is True
assert ll.to_list() == [0, 1, 3]
assert ll.delete(0) is True
assert ll.to_list() == [1, 3]
assert ll.delete(9) is False

ll.reverse()
assert ll.to_list() == [3, 1]
ll.reverse()
assert ll.to_list() == [1, 3]

single = LinkedList()
single.append("a")
single.reverse()
assert single.to_list() == ["a"]
