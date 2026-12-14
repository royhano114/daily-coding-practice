# Day 14 — Binary tree

- Date: 2026-12-14
- Theme: 二叉树 (binary tree)
- File: `binary_tree.py`

## Approach

A `Node` holds a value plus optional left and right children. The
three depth-first traversals differ only in when the node's own
value is emitted: `inorder` walks left, node, right (sorted order
for a search tree), `preorder` walks node, left, right, and
`postorder` walks left, right, node. `height` returns the longest
root-to-leaf path counted in nodes, with an empty tree at 0, and
`count_nodes` sums the whole tree. Every function treats `None` as
the empty tree, so recursion needs no special cases.

## Run

From the repository root:

```bash
python3 day-14/binary_tree.py
```

Running the file also executes the `assert` self-tests at the bottom:
all three traversals, height and node count on a balanced tree, the
empty tree, a single node, and a right-leaning chain. If any
assertion fails, Python exits with an `AssertionError`.
