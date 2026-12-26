# Day 26: Depth-First Search

Two DFS exercises in `dfs.py`, the counterpart to Day 25's BFS:

- `dfs_order(graph, start)` — reachable nodes in DFS preorder. DFS
  follows one path as far as it goes before backtracking, so on the
  test graph it dives `A -> B -> D` where BFS would visit `C` second.
  Written iteratively with a stack of iterators, so the order matches
  the recursive version and deep graphs cannot overflow the call stack.
- `has_cycle(graph)` — cycle detection in a directed graph with the
  three-colour trick: white (unvisited), grey (on the current path),
  black (finished). An edge to a grey node closes a cycle; an edge to
  a black node is only a cross edge, as the diamond test shows.

Run the self-tests:

```bash
python3 day-26/dfs.py
```
