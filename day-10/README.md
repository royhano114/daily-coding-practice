# Day 10 — Queue

- Date: 2026-12-10
- Theme: 队列 (queue, FIFO)
- File: `queue.py`

## Approach

`Queue` is a first-in, first-out collection backed by
`collections.deque`, which adds to the back and removes from the
front in O(1) each: `enqueue` appends, `dequeue` pops from the left,
`peek` reads the front without removing it, and `is_empty` / `len`
report the size. `dequeue` and `peek` on an empty queue raise
`IndexError`.

`breadth_first(graph, start)` shows a classic queue use: enqueue the
start node, then repeatedly dequeue a node, record it, and enqueue
its unseen neighbours. Nodes are therefore visited level by level —
every node at one distance from the start before any node further
away — and the `seen` set keeps each node enqueued only once.

## Run

From the repository root:

```bash
python3 day-10/queue.py
```

Running the file also executes the `assert` self-tests at the bottom:
empty-queue errors, FIFO order across interleaved enqueues and
dequeues, and breadth-first visit order including a leaf node and a
node absent from the graph. If any assertion fails, Python exits
with an `AssertionError`.
