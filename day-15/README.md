# Day 15 — Heap

- Date: 2026-12-15
- Theme: 最小堆 (min-heap)
- File: `heap.py`

## Approach

`MinHeap` stores a complete binary tree in a list: the children of
index `i` live at `2i + 1` and `2i + 2`, and every parent is no
larger than its children, so the minimum sits at index 0. `push`
appends and bubbles the new item up until its parent is smaller;
`pop` takes the root, moves the last item into its place and
bubbles it down toward the smaller child. Building from an existing
list heapifies bottom-up, starting from the last parent.
`kth_smallest(items, k)` heapifies once and pops `k` times.

## Run

From the repository root:

```bash
python3 day-15/heap.py
```

Running the file also executes the `assert` self-tests at the bottom:
push/pop ordering with duplicates, heapifying an unsorted list,
`kth_smallest` at both ends, and the errors for an empty heap and
an out-of-range `k`. If any assertion fails, Python exits with an
`AssertionError`.
