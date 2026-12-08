# Day 8 — Linked list

- Date: 2026-12-08
- Theme: 链表 (singly linked list)
- File: `linked_list.py`

## Approach

A `Node` holds one `value` and a `next` pointer to the following
node. `LinkedList` keeps only a `head` pointer: `append` walks to
the last node and links a new one there, `prepend` makes a new head
pointing at the old one, `find` scans from the head for the first
matching value, `delete` unlinks the first matching node (handling
the head case separately), and `reverse` rewires the `next` pointers
in one pass. `to_list` walks the chain and collects the values.

## Run

From the repository root:

```bash
python3 day-08/linked_list.py
```

Running the file also executes the `assert` self-tests at the bottom:
empty-list behaviour, append / prepend order, find hits and misses,
deleting the head, a middle node and a missing value, and reversing
two-element and single-element lists. If any assertion fails,
Python exits with an `AssertionError`.
