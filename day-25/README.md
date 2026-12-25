# Day 25: Breadth-First Search

Two BFS exercises in `bfs.py`:

- `shortest_path(graph, start, goal)` — a path using the fewest edges.
  BFS explores in rings of increasing distance from the start, so the
  first time it reaches the goal, no shorter route can exist. Parents
  recorded along the way rebuild the path.
- `level_order(graph, start)` — reachable nodes grouped by distance,
  one list per ring.

The BFS pattern: a queue for the frontier, and a visited set marked
when a node is *enqueued* — mark it on dequeue instead and the same
node can enter the queue twice. On unweighted graphs BFS is the
shortest-path algorithm; weighted graphs need Dijkstra instead.

Run the self-tests:

```bash
python3 day-25/bfs.py
```
