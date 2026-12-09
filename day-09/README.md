# Day 9 — Hash table

- Date: 2026-12-09
- Theme: 哈希表 (hash table, chaining)
- File: `hash_table.py`

## Approach

`HashTable` stores `(key, value)` pairs in a list of buckets. The
bucket for a key is `hash(key) % len(buckets)`, so `get` and `put`
only scan one bucket — O(1) on average. Collisions, where different
keys land in the same bucket, are handled by chaining: each bucket
is a small list searched linearly. Updating an existing key replaces
its pair instead of adding a duplicate. When the load factor passes
0.75 the table doubles its buckets and rehashes every entry, keeping
buckets short. `delete` removes a pair and reports whether the key
was present, and `in` / `len` work as expected.

## Run

From the repository root:

```bash
python3 day-09/hash_table.py
```

Running the file also executes the `assert` self-tests at the bottom:
missing-key lookups and defaults, insert / update / delete, and
inserting 100 keys into a small table to force several resizes,
checking every key stays reachable. If any assertion fails, Python
exits with an `AssertionError`.
