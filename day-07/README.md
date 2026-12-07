# Day 7 — Recursion

- Date: 2026-12-07
- Theme: 递归 (recursion)
- File: `recursion.py`

## Approach

Each function calls itself on a smaller input and stops at a base
case: `factorial(n) = n * factorial(n - 1)` with `factorial(0) = 1`;
`fibonacci(n) = fibonacci(n - 1) + fibonacci(n - 2)` with
`fibonacci(0) = 0` and `fibonacci(1) = 1`, memoized with
`functools.lru_cache` so the naive exponential recursion stays fast;
`recursive_sum` adds the first element to the sum of the rest, with
an empty list summing to 0; `reverse_string` moves the first
character to the end of the reversed remainder. Negative inputs to
`factorial` and `fibonacci` raise `ValueError`.

## Run

From the repository root:

```bash
python3 day-07/recursion.py
```

Running the file also executes the `assert` self-tests at the bottom:
factorial and Fibonacci values, list sums including empty and
negative numbers, string reversal including empty and palindrome
inputs, and the negative-input errors. If any assertion fails,
Python exits with an `AssertionError`.
