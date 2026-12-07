"""Day 7: recursion.

Solve a problem by calling the same function on a smaller input, with
a base case that stops the recursion.

Usage: python3 day-07/recursion.py
"""

from functools import lru_cache


def factorial(n: int) -> int:
    """Return n! (n factorial). n must be >= 0."""
    if n < 0:
        raise ValueError("factorial is not defined for negative numbers")
    if n <= 1:
        return 1
    return n * factorial(n - 1)


@lru_cache(maxsize=None)
def fibonacci(n: int) -> int:
    """Return the nth Fibonacci number (fib(0) = 0, fib(1) = 1)."""
    if n < 0:
        raise ValueError("fibonacci is not defined for negative numbers")
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def recursive_sum(numbers: list[int]) -> int:
    """Return the sum of a list, computed recursively."""
    if not numbers:
        return 0
    return numbers[0] + recursive_sum(numbers[1:])


def reverse_string(text: str) -> str:
    """Return *text* reversed, computed recursively."""
    if len(text) <= 1:
        return text
    return reverse_string(text[1:]) + text[0]


def main() -> None:
    print(f"factorial(5) = {factorial(5)}")
    print(f"fibonacci(10) = {fibonacci(10)}")
    print(f"recursive_sum([1, 2, 3, 4]) = {recursive_sum([1, 2, 3, 4])}")
    print(f"reverse_string('hello') = {reverse_string('hello')!r}")


if __name__ == "__main__":
    main()


# Self-tests.
assert factorial(0) == 1
assert factorial(1) == 1
assert factorial(5) == 120
assert factorial(10) == 3628800
try:
    factorial(-1)
except ValueError:
    pass
else:
    raise AssertionError("factorial(-1) should raise ValueError")

assert fibonacci(0) == 0
assert fibonacci(1) == 1
assert fibonacci(2) == 1
assert fibonacci(10) == 55
assert fibonacci(20) == 6765

assert recursive_sum([]) == 0
assert recursive_sum([7]) == 7
assert recursive_sum([1, 2, 3, 4]) == 10
assert recursive_sum([-1, 1, 5]) == 5

assert reverse_string("") == ""
assert reverse_string("a") == "a"
assert reverse_string("hello") == "olleh"
assert reverse_string("racecar") == "racecar"
