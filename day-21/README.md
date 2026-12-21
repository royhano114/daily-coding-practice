# Day 21: Sliding Window

Two sliding-window exercises in `sliding_window.py`:

- `max_subarray_sum(nums, k)` — maximum sum of any contiguous subarray
  of fixed length `k`. Compute the first window's sum once, then slide
  by adding the entering element and subtracting the leaving one,
  giving O(n) time.
- `longest_unique_substring(s)` — length of the longest substring
  without repeating characters. A variable-size window tracks the last
  index of each character; when a repeat falls inside the window, the
  left edge jumps past it.

## Run

```bash
python3 day-21/sliding_window.py
```

The script runs assert-based self-tests and prints
`sliding window: all tests passed` on success.
