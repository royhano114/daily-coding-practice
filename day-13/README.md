# Day 13 — Dynamic programming

- Date: 2026-12-13
- Theme: 动态规划 (dynamic programming)
- File: `dynamic_programming.py`

## Approach

`min_coins(coins, amount)` builds a table where `best[t]` is the
fewest coins summing to `t`. Starting from `best[0] = 0`, each
target tries every coin that fits: `best[t] = min(best[t],
best[t - coin] + 1)`. Amounts that stay unreachable return `-1`.
`knapsack(weights, values, capacity)` solves the 0/1 knapsack with
a one-row table where `best[r]` is the best value fitting in `r`
weight. For each item it walks capacity backwards, so the item
cannot be counted twice in its own round; mismatched `weights` and
`values` lengths raise `ValueError`.

## Run

From the repository root:

```bash
python3 day-13/dynamic_programming.py
```

Running the file also executes the `assert` self-tests at the bottom:
reachable and unreachable coin amounts, the zero amount, knapsack
optima including empty and zero-capacity cases, and the length
mismatch error. If any assertion fails, Python exits with an
`AssertionError`.
