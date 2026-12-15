"""Day 15: heap.

A min-heap built on a plain list: the smallest item is always at
the root, and push/pop restore that property by bubbling items
up or down the tree stored in the list.

Usage: python3 day-15/heap.py
"""


class MinHeap:
    """A binary min-heap. Items must be comparable with <."""

    def __init__(self, items=None):
        self._items = list(items) if items else []
        for index in range(len(self._items) // 2 - 1, -1, -1):
            self._bubble_down(index)

    def __len__(self) -> int:
        return len(self._items)

    def peek(self):
        """Return the smallest item without removing it."""
        if not self._items:
            raise IndexError("peek from empty heap")
        return self._items[0]

    def push(self, item) -> None:
        self._items.append(item)
        self._bubble_up(len(self._items) - 1)

    def pop(self):
        """Remove and return the smallest item."""
        if not self._items:
            raise IndexError("pop from empty heap")
        smallest = self._items[0]
        last = self._items.pop()
        if self._items:
            self._items[0] = last
            self._bubble_down(0)
        return smallest

    def _bubble_up(self, index: int) -> None:
        while index > 0:
            parent = (index - 1) // 2
            if self._items[index] < self._items[parent]:
                self._items[index], self._items[parent] = (
                    self._items[parent],
                    self._items[index],
                )
                index = parent
            else:
                break

    def _bubble_down(self, index: int) -> None:
        size = len(self._items)
        while True:
            smallest = index
            left, right = 2 * index + 1, 2 * index + 2
            if left < size and self._items[left] < self._items[smallest]:
                smallest = left
            if right < size and self._items[right] < self._items[smallest]:
                smallest = right
            if smallest == index:
                break
            self._items[index], self._items[smallest] = (
                self._items[smallest],
                self._items[index],
            )
            index = smallest


def kth_smallest(items: list, k: int):
    """Return the k-th smallest item (k starts at 1)."""
    if not 1 <= k <= len(items):
        raise ValueError("k out of range")
    heap = MinHeap(items)
    result = None
    for _ in range(k):
        result = heap.pop()
    return result


def main() -> None:
    heap = MinHeap([5, 3, 8, 1])
    print("peek:", heap.peek())
    print("popped in order:", [heap.pop() for _ in range(4)])
    print("kth_smallest([7, 2, 9, 4], 3) =", kth_smallest([7, 2, 9, 4], 3))


if __name__ == "__main__":
    main()


# Self-tests.
heap = MinHeap()
assert len(heap) == 0
for value in [5, 3, 8, 1, 3]:
    heap.push(value)
assert len(heap) == 5
assert heap.peek() == 1
assert [heap.pop() for _ in range(5)] == [1, 3, 3, 5, 8]
assert len(heap) == 0

heap = MinHeap([9, 4, 7, 1, 2])
assert heap.peek() == 1
assert [heap.pop() for _ in range(5)] == [1, 2, 4, 7, 9]

assert kth_smallest([7, 2, 9, 4], 1) == 2
assert kth_smallest([7, 2, 9, 4], 3) == 7
assert kth_smallest([7, 2, 9, 4], 4) == 9

for bad_call in (lambda: MinHeap().pop(), lambda: MinHeap().peek()):
    try:
        bad_call()
    except IndexError:
        pass
    else:
        raise AssertionError("empty heap should raise IndexError")

try:
    kth_smallest([1, 2], 3)
except ValueError:
    pass
else:
    raise AssertionError("k out of range should raise ValueError")
