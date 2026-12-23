# Day 23: Backtracking

Two backtracking exercises in `backtracking.py`:

- `subsets(nums)` — all subsets of a list of distinct numbers. At each
  step it records the current path, then tries adding each remaining
  element, recurses, and undoes the choice (`path.pop()`).
- `permutations(nums)` — all orderings of a list of distinct numbers.
  It tries each unused element next, recurses, then undoes both the
  path and the used-flag.

The pattern in both: choose, explore, un-choose. That undo step is what
lets one shared `path` list enumerate every possibility.

Run the self-tests:

```bash
python3 day-23/backtracking.py
```
