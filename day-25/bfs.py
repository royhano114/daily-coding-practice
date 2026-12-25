"""Day 25: Breadth-first search (BFS).

Two classic BFS exercises on unweighted graphs:

- shortest_path(graph, start, goal): fewest edges from start to goal.
  BFS explores in rings of increasing distance, so the first time it
  reaches the goal it has used the fewest possible edges.
- level_order(graph, start): nodes grouped by distance from start,
  one list per ring. Same queue, just recording when each ring ends.

The BFS pattern: a queue for the frontier, a visited set marked when a
node is enqueued (not when dequeued, or it can be queued twice), and
distances/parents recorded at enqueue time.
"""

from collections import deque


def shortest_path(graph, start, goal):
    """Return a shortest path (list of nodes) from start to goal, or None."""
    if start == goal:
        return [start]
    parent = {start: None}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbour in graph.get(node, []):
            if neighbour in parent:
                continue
            parent[neighbour] = node
            if neighbour == goal:
                path = [goal]
                while parent[path[-1]] is not None:
                    path.append(parent[path[-1]])
                return path[::-1]
            queue.append(neighbour)
    return None


def level_order(graph, start):
    """Return nodes reachable from start, grouped by distance from it."""
    levels = []
    seen = {start}
    frontier = [start]
    while frontier:
        levels.append(frontier)
        next_frontier = []
        for node in frontier:
            for neighbour in graph.get(node, []):
                if neighbour not in seen:
                    seen.add(neighbour)
                    next_frontier.append(neighbour)
        frontier = next_frontier
    return levels


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
        "G": [],  # unreachable island
    }

    assert shortest_path(graph, "A", "A") == ["A"]
    assert shortest_path(graph, "A", "D") == ["A", "B", "D"]
    # Two shortest routes to F (via C or via E); either is 2 edges.
    path = shortest_path(graph, "A", "F")
    assert path[0] == "A" and path[-1] == "F" and len(path) == 3
    assert shortest_path(graph, "A", "G") is None
    assert shortest_path({}, "A", "B") is None

    assert level_order(graph, "A") == [["A"], ["B", "C"], ["D", "E", "F"]]
    assert level_order(graph, "G") == [["G"]]
    assert level_order({}, "A") == [["A"]]

    print("All BFS self-tests passed.")
