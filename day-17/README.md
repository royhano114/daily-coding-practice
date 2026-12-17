# Day 17: Union-Find

A disjoint-set (union-find) structure that tracks which elements belong to
the same group. It supports `union(a, b)` to merge two groups,
`connected(a, b)` to test whether two elements share a group, and
`count_sets()` to count the groups.

Two optimizations keep operations almost constant time:

- **Path compression** in `find`: after walking up to the root, every node
  on the path is re-pointed directly at the root.
- **Union by rank**: the shorter tree is attached under the taller one, so
  trees stay shallow.

## Run

```bash
python3 day-17/union_find.py
```

Running the file executes a small set of `assert` self-tests covering
merging, connectivity, set counting, and lazily added elements.
