"""Day 10: queue.

A queue is a first-in, first-out (FIFO) collection: items leave in
the order they arrived, like people in a line. This file implements
a Queue with a deque and uses it for a simple breadth-first walk.

Usage: python3 day-10/queue.py
"""

from collections import deque


class Queue:
    """A simple FIFO queue backed by a deque."""

    def __init__(self):
        self._items = deque()

    def enqueue(self, item) -> None:
        """Add *item* to the back of the queue."""
        self._items.append(item)

    def dequeue(self):
        """Remove and return the front item; raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._items.popleft()

    def peek(self):
        """Return the front item without removing it."""
        if self.is_empty():
            raise IndexError("peek from empty queue")
        return self._items[0]

    def is_empty(self) -> bool:
        return not self._items

    def __len__(self) -> int:
        return len(self._items)


def breadth_first(graph: dict[str, list[str]], start: str) -> list[str]:
    """Visit nodes level by level from *start*, using a queue."""
    visited: list[str] = []
    seen = {start}
    queue = Queue()
    queue.enqueue(start)
    while not queue.is_empty():
        node = queue.dequeue()
        visited.append(node)
        for neighbour in graph.get(node, []):
            if neighbour not in seen:
                seen.add(neighbour)
                queue.enqueue(neighbour)
    return visited


def main() -> None:
    queue = Queue()
    for name in ("Alice", "Bob", "Carol"):
        queue.enqueue(name)
    print("front:", queue.peek())
    while not queue.is_empty():
        print("serving:", queue.dequeue())

    graph = {"A": ["B", "C"], "B": ["D"], "C": ["D", "E"], "D": [], "E": []}
    print("breadth_first:", breadth_first(graph, "A"))


if __name__ == "__main__":
    main()


# Self-tests.
queue = Queue()
assert queue.is_empty()
assert len(queue) == 0
try:
    queue.dequeue()
except IndexError:
    pass
else:
    raise AssertionError("dequeue from empty queue should raise IndexError")
try:
    queue.peek()
except IndexError:
    pass
else:
    raise AssertionError("peek from empty queue should raise IndexError")

queue.enqueue(1)
queue.enqueue(2)
queue.enqueue(3)
assert len(queue) == 3
assert queue.peek() == 1
assert queue.dequeue() == 1
assert queue.dequeue() == 2
queue.enqueue(4)
assert queue.peek() == 3
assert queue.dequeue() == 3
assert queue.dequeue() == 4
assert queue.is_empty()

graph = {"A": ["B", "C"], "B": ["D"], "C": ["D", "E"], "D": [], "E": []}
assert breadth_first(graph, "A") == ["A", "B", "C", "D", "E"]
assert breadth_first(graph, "D") == ["D"]
assert breadth_first({}, "X") == ["X"]
