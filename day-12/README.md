# Day 12 — String processing

- Date: 2026-12-12
- Theme: 字符串处理 (string processing)
- File: `string_processing.py`

## Approach

`is_anagram(first, second)` normalizes both strings — lowercased,
with everything that is not a letter or digit dropped — then
compares their character counts with `collections.Counter`, so
"Dormitory" matches "dirty room". `first_unique_char(text)` counts
every character once, then scans again for the first whose count is
1, returning `None` when there is none. `run_length_encode(text)`
walks the string tracking the current character and how long its
run has lasted, emitting `char + count` pairs, so "aaabbc" becomes
"a3b2c1" and a run of ten becomes "a10".

## Run

From the repository root:

```bash
python3 day-12/string_processing.py
```

Running the file also executes the `assert` self-tests at the bottom:
anagrams with case, spaces and punctuation, first-unique hits and
misses including the empty string, and run-length encoding of empty,
single, mixed and long-run inputs. If any assertion fails, Python
exits with an `AssertionError`.
