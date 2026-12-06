# Day 6 — Stack

- Date: 2026-12-06
- Theme: 栈 (stack, LIFO)
- File: `stack.py`

## Approach

`Stack` is a last-in, first-out collection backed by a list: `push`
adds to the top, `pop` removes and returns the top item, `peek`
reads it without removing it, and `is_empty` / `len` report the size.
`pop` and `peek` on an empty stack raise `IndexError`.

`is_balanced(text)` uses a stack to check brackets: push every
opening bracket `([{`, and on a closing bracket `)]}` pop the top
and check it is the matching opener. Non-bracket characters are
ignored. The text is balanced only when no mismatch occurs and
the stack is empty at the end.

## Run

From the repository root:

```bash
python3 day-06/stack.py
```

Running the file also executes the `assert` self-tests at the bottom:
stack push / pop / peek / empty behaviour, balanced and unbalanced
bracket strings, and mismatched or unclosed brackets. If any
assertion fails, Python exits with an `AssertionError`.
