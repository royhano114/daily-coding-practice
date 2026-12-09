"""Day 9: hash table.

A hash table maps keys to buckets with a hash function, so lookup
is O(1) on average. Collisions (different keys in the same bucket)
are handled here by chaining: each bucket holds a small list.

Usage: python3 day-09/hash_table.py
"""


class HashTable:
    """A string-keyed hash table with chaining and resizing."""

    def __init__(self, capacity: int = 8):
        self._buckets: list[list[tuple[str, object]]] = [
            [] for _ in range(capacity)
        ]
        self._size = 0

    def _index(self, key: str) -> int:
        return hash(key) % len(self._buckets)

    def put(self, key: str, value) -> None:
        """Insert or update *key* with *value*."""
        bucket = self._buckets[self._index(key)]
        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self._size += 1
        if self._size > len(self._buckets) * 0.75:
            self._resize()

    def get(self, key: str, default=None):
        """Return the value for *key*, or *default* if missing."""
        for existing_key, value in self._buckets[self._index(key)]:
            if existing_key == key:
                return value
        return default

    def delete(self, key: str) -> bool:
        """Remove *key*. Return True if it was present."""
        bucket = self._buckets[self._index(key)]
        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                del bucket[i]
                self._size -= 1
                return True
        return False

    def __contains__(self, key: str) -> bool:
        return self.get(key, _MISSING) is not _MISSING

    def __len__(self) -> int:
        return self._size

    def _resize(self) -> None:
        """Double the number of buckets and rehash every entry."""
        old_buckets = self._buckets
        self._buckets = [[] for _ in range(len(old_buckets) * 2)]
        self._size = 0
        for bucket in old_buckets:
            for key, value in bucket:
                self.put(key, value)


_MISSING = object()


def main() -> None:
    table = HashTable()
    table.put("apple", 3)
    table.put("banana", 5)
    table.put("apple", 4)
    print("apple:", table.get("apple"))
    print("banana:", table.get("banana"))
    print("cherry:", table.get("cherry", "not found"))
    print("size:", len(table))


if __name__ == "__main__":
    main()


# Self-tests.
table = HashTable()
assert len(table) == 0
assert table.get("missing") is None
assert table.get("missing", "fallback") == "fallback"
assert "missing" not in table
assert table.delete("missing") is False

table.put("a", 1)
table.put("b", 2)
assert table.get("a") == 1
assert table.get("b") == 2
assert "a" in table
assert len(table) == 2

table.put("a", 10)
assert table.get("a") == 10
assert len(table) == 2

assert table.delete("a") is True
assert table.get("a") is None
assert len(table) == 1

# Inserting many keys triggers resizing; all must stay reachable.
big = HashTable(capacity=4)
for i in range(100):
    big.put(f"key{i}", i)
assert len(big) == 100
for i in range(100):
    assert big.get(f"key{i}") == i
assert big.delete("key50") is True
assert big.get("key50") is None
assert len(big) == 99
