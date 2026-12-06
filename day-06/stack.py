"""Day 6: stack.

A stack is a last-in, first-out (LIFO) collection. This file implements
a small Stack and uses it to check whether brackets are balanced.

Usage: python3 day-06/stack.py
"""


class Stack:
    """A simple LIFO stack backed by a list."""

    def __init__(self) -> None:
        self._items: list = []

    def push(self, item) -> None:
        """Put *item* on top of the stack."""
        self._items.append(item)

    def pop(self):
        """Remove and return the top item; raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        """Return the top item without removing it."""
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        return not self._items

    def __len__(self) -> int:
        return len(self._items)


_PAIRS = {")": "(", "]": "[", "}": "{"}


def is_balanced(text: str) -> bool:
    """Return True when every bracket in *text* is closed in order.

    Non-bracket characters are ignored, so "a(b)c" is balanced.
    """
    stack = Stack()
    for char in text:
        if char in "([{":
            stack.push(char)
        elif char in ")]}":
            if stack.is_empty() or stack.pop() != _PAIRS[char]:
                return False
    return stack.is_empty()


def main() -> None:
    for text in ("()", "([{}])", "(]", "([)]", "a*(b+[c-d])", ""):
        print(f"is_balanced({text!r}) = {is_balanced(text)}")


if __name__ == "__main__":
    main()


# Self-tests.
stack = Stack()
assert stack.is_empty()
assert len(stack) == 0
stack.push(1)
stack.push(2)
assert len(stack) == 2
assert stack.peek() == 2
assert stack.pop() == 2
assert stack.pop() == 1
assert stack.is_empty()
try:
    stack.pop()
except IndexError:
    pass
else:
    raise AssertionError("pop from empty stack should raise IndexError")

assert is_balanced("") is True
assert is_balanced("()") is True
assert is_balanced("([])") is True
assert is_balanced("([{}])") is True
assert is_balanced("a*(b+[c-d])") is True
assert is_balanced("(") is False
assert is_balanced(")") is False
assert is_balanced("(]") is False
assert is_balanced("([)]") is False
assert is_balanced("((())") is False
assert is_balanced("())(") is False
