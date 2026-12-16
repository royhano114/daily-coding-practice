# Day 16: Trie (prefix tree)

Implements a trie that stores words character by character, so words
sharing a prefix share the path for that prefix.

## What it does

- `insert(word)` — add a word (duplicate inserts are a no-op).
- `search(word)` — `True` only if the exact word was inserted.
- `starts_with(prefix)` — `True` if any inserted word starts with the prefix.
- `words_with_prefix(prefix)` — all inserted words with that prefix, sorted
  (autocomplete).
- `len(trie)` and `word in trie` are also supported.

Each node holds a dict of child nodes keyed by character plus an
`is_end` flag marking the end of a stored word. Lookup, insert, and
prefix checks all run in O(length of the word/prefix).

## Run

```bash
python3 day-16/trie.py
```

Runs the built-in `assert` self-tests and prints
`All trie tests passed.`
