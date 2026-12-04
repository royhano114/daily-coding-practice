# Day 4 — Binary search

- Date: 2026-12-04
- Theme: 二分查找 (binary search)
- File: `binary_search.py`

## Approach

`binary_search(numbers, target)` works on a sorted list. It keeps a
`left` / `right` window, checks the middle element, and halves the
window each step: go right if the middle is smaller than the target,
go left if it is larger. It returns the index when found, or `-1`
when the window closes without a match. Time complexity is O(log n).

## Run

From the repository root:

```bash
python3 day-04/binary_search.py
```

Running the file also executes the `assert` self-tests at the bottom:
empty and single-element lists, first / middle / last element, missing
values below, between and above the range, and negative numbers.
If any assertion fails, Python exits with an `AssertionError`.
