"""Day 13: dynamic programming.

Two classic DP exercises: the fewest coins that make an amount,
and the 0/1 knapsack. Both fill a table bottom-up, reusing answers
to smaller subproblems instead of recomputing them.

Usage: python3 day-13/dynamic_programming.py
"""


def min_coins(coins: list[int], amount: int) -> int:
    """Return the fewest coins that sum to *amount*, or -1.

    Each denomination may be used any number of times. A zero
    amount needs zero coins.
    """
    if amount < 0:
        return -1
    unreachable = amount + 1
    best = [unreachable] * (amount + 1)
    best[0] = 0
    for target in range(1, amount + 1):
        for coin in coins:
            if coin <= target:
                best[target] = min(best[target], best[target - coin] + 1)
    return best[amount] if best[amount] != unreachable else -1


def knapsack(weights: list[int], values: list[int], capacity: int) -> int:
    """Return the best total value fitting in *capacity* weight.

    Each item may be taken at most once (0/1 knapsack). Items are
    paired by position: weights[i] goes with values[i].
    """
    if len(weights) != len(values):
        raise ValueError("weights and values must have the same length")
    if capacity < 0:
        return 0
    best = [0] * (capacity + 1)
    for weight, value in zip(weights, values):
        # Walk capacity backwards so each item is used at most once.
        for room in range(capacity, weight - 1, -1):
            best[room] = max(best[room], best[room - weight] + value)
    return best[capacity]


def main() -> None:
    print("min_coins([1, 2, 5], 11) =", min_coins([1, 2, 5], 11))
    print("knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7) =",
          knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7))


if __name__ == "__main__":
    main()


# Self-tests.
assert min_coins([1, 2, 5], 11) == 3
assert min_coins([2], 3) == -1
assert min_coins([1], 0) == 0
assert min_coins([1, 3, 4], 6) == 2
assert min_coins([], 5) == -1
assert min_coins([5, 10], -1) == -1

assert knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7) == 9
assert knapsack([], [], 10) == 0
assert knapsack([2, 3], [3, 4], 1) == 0
assert knapsack([2, 3, 4], [3, 4, 5], 5) == 7
assert knapsack([1], [10], 0) == 0
try:
    knapsack([1, 2], [3], 5)
except ValueError:
    pass
else:
    raise AssertionError("mismatched lengths should raise ValueError")
