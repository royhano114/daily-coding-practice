# Day 22: Two Pointers

Two two-pointer exercises in `two_pointers.py`:

- `two_sum_sorted(nums, target)` — find a pair in a sorted list that
  adds up to `target`. Start with pointers at both ends: if the sum
  is too small move the left pointer right, if too big move the
  right pointer left, giving O(n) time and O(1) extra space.
- `remove_duplicates(nums)` — compact a sorted list in place so each
  value appears once. A read pointer scans ahead while a write
  pointer marks where the next distinct value belongs.

## Run

```bash
python3 day-22/two_pointers.py
```

The script runs assert-based self-tests and prints
`two pointers: all tests passed` on success.
