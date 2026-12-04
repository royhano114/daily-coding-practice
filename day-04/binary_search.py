"""Day 4: binary search.

Search for a target in a sorted list in O(log n) time.
Returns the index of the target, or -1 if it is not present.

Usage: python3 day-04/binary_search.py
"""


def binary_search(numbers: list[int], target: int) -> int:
    """Return the index of *target* in sorted *numbers*, or -1."""
    left, right = 0, len(numbers) - 1
    while left <= right:
        mid = (left + right) // 2
        if numbers[mid] == target:
            return mid
        if numbers[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def main() -> None:
    numbers = [1, 3, 5, 7, 9, 11, 13]
    for target in (7, 1, 13, 8):
        print(f"binary_search({numbers}, {target}) = {binary_search(numbers, target)}")


if __name__ == "__main__":
    main()


# Self-tests.
assert binary_search([], 1) == -1
assert binary_search([5], 5) == 0
assert binary_search([5], 3) == -1
assert binary_search([1, 3, 5, 7, 9], 1) == 0
assert binary_search([1, 3, 5, 7, 9], 5) == 2
assert binary_search([1, 3, 5, 7, 9], 9) == 4
assert binary_search([1, 3, 5, 7, 9], 4) == -1
assert binary_search([1, 3, 5, 7, 9], 0) == -1
assert binary_search([1, 3, 5, 7, 9], 10) == -1
assert binary_search([-5, -2, 0, 3, 8], -2) == 1
assert binary_search([-5, -2, 0, 3, 8], 8) == 4
