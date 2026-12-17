"""Day 17: Union-Find (disjoint set) with path compression and union by rank."""


class UnionFind:
    """Track disjoint sets of hashable elements."""

    def __init__(self, elements=()):
        self.parent = {}
        self.rank = {}
        for element in elements:
            self.add(element)

    def add(self, element):
        if element not in self.parent:
            self.parent[element] = element
            self.rank[element] = 0

    def find(self, element):
        """Return the representative of element's set, compressing the path."""
        self.add(element)
        root = element
        while self.parent[root] != root:
            root = self.parent[root]
        # Path compression: point every node on the way straight at root.
        while self.parent[element] != root:
            self.parent[element], element = root, self.parent[element]
        return root

    def union(self, a, b):
        """Merge the sets containing a and b. Return True if they were separate."""
        root_a, root_b = self.find(a), self.find(b)
        if root_a == root_b:
            return False
        # Union by rank: attach the shorter tree under the taller one.
        if self.rank[root_a] < self.rank[root_b]:
            root_a, root_b = root_b, root_a
        self.parent[root_b] = root_a
        if self.rank[root_a] == self.rank[root_b]:
            self.rank[root_a] += 1
        return True

    def connected(self, a, b):
        return self.find(a) == self.find(b)

    def count_sets(self):
        return len({self.find(element) for element in list(self.parent)})


def _self_test():
    uf = UnionFind(range(6))
    assert uf.count_sets() == 6
    assert uf.union(0, 1)
    assert uf.union(1, 2)
    assert not uf.union(0, 2)  # already in the same set
    assert uf.connected(0, 2)
    assert not uf.connected(0, 3)
    uf.union(3, 4)
    assert uf.count_sets() == 3  # {0,1,2}, {3,4}, {5}
    uf.union(2, 4)
    assert uf.connected(0, 4)
    assert uf.count_sets() == 2
    # Elements can also be added lazily via find/union.
    uf.union("a", "b")
    assert uf.connected("a", "b")
    assert uf.count_sets() == 3


if __name__ == "__main__":
    _self_test()
    print("All union-find self-tests passed.")
