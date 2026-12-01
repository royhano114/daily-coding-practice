# Day 1 — Palindrome check

- Date: 2026-12-01
- Theme: 回文判断 (palindrome check)
- File: `palindrome.py`

## Approach

`is_palindrome(text)` first cleans the input: it keeps only
alphanumeric characters and lowercases them, so case and punctuation
do not matter. Then it compares the cleaned string with its reverse
(`cleaned[::-1]`). Equal means palindrome, different means not.

## Run

From the repository root:

```bash
python3 day-01/palindrome.py
```

Running the file also executes the `assert` self-tests at the bottom.
If any assertion fails, Python exits with an `AssertionError`.
