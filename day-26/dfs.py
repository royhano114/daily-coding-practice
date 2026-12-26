"""Day 26: Depth-first search (DFS).

The counterpart to Day 25's BFS. Where BFS explores in rings, DFS
follows one path as far as it goes, then backtracks. A stack (or
recursion) replaces BFS's queue.

- dfs_order(graph, start): nodes in the order DFS first visits them.
  Iterative, with an explicit stack of iterators so the order matches
  the recursive version exactly and deep graphs cannot overflow the
  call stack.
- has_cycle(graph): cycle detection in a directed graph, using the
  three-colour trick. White = unvisited, grey = on the current path,
  black = finished. An edge to a grey node closes a cycle; an edge to
  a black node is just a cross edge and proves nothing.
"""


def dfs_order(graph, start):
    """Return reachable nodes in DFS preorder from start."""
    order = [start]
    seen = {start}
    stack = [(start, iter(graph.get(start, [])))]
    while stack:
        _, neighbours = stack[-1]
        for neighbour in neighbours:
            if neighbour not in seen:
                seen.add(neighbour)
                order.append(neighbour)
                stack.append((neighbour, iter(graph.get(neighbour, []))))
                break
        else:
            stack.pop()
    return order


def has_cycle(graph):
    """Return True if the directed graph contains a cycle."""
    WHITE, GREY, BLACK = 0, 1, 2
    colour = {node: WHITE for node in graph}

    def visit(node):
        colour[node] = GREY
        for neighbour in graph.get(node, []):
            state = colour.get(neighbour, WHITE)
            if state == GREY:
                return True
            if state == WHITE and visit(neighbour):
                return True
        colour[node] = BLACK
        return False

    return any(colour[node] == WHITE and visit(node) for node in graph)


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["D", "E"],
        "C": ["F"],
        "D": [],
        "E": ["F"],
        "F": [],
        "G": [],  # unreachable island
    }

    # DFS dives A -> B -> D first; BFS (Day 25) would visit C second.
    assert dfs_order(graph, "A") == ["A", "B", "D", "E", "F", "C"]
    assert dfs_order(graph, "G") == ["G"]
    assert dfs_order({}, "A") == ["A"]
    # A back edge to an already-seen node must not revisit it.
    assert dfs_order({"A": ["B"], "B": ["A"]}, "A") == ["A", "B"]

    assert has_cycle(graph) is False
    assert has_cycle({"A": ["B"], "B": ["C"], "C": ["A"]}) is True
    assert has_cycle({"A": ["A"]}) is True  # self-loop
    # Diamond: D is reached twice but finished before the second time,
    # so the cross edge C -> D is not a cycle.
    assert has_cycle({"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}) is False
    assert has_cycle({}) is False

    print("All DFS self-tests passed.")
