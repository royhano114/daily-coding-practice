# Day 11 — File handling

- Date: 2026-12-11
- Theme: 文件处理 (file handling)
- File: `file_handling.py`

## Approach

The exercise works with plain-text files using `pathlib.Path` and
explicit UTF-8 encoding. `count_stats(text)` counts lines with
`splitlines` (a trailing newline adds no extra line), words with
`split` on whitespace, characters with `len`, and the longest line
in characters. `summarize_file(path)` reads a file and returns those
stats, and `write_summary(source, destination)` writes them one per
line (`lines: N`, `words: N`, `chars: N`, `longest_line: N`) to a
second file and returns the same dict.

## Run

From the repository root:

```bash
python3 day-11/file_handling.py
```

Running the file also executes the `assert` self-tests at the bottom:
empty and multi-line text stats, whitespace handling, and a round
trip through real files in a temporary directory — read, summarize
and write the summary, then read it back and compare. The temporary
directory is removed afterwards, so no files are left behind. If any
assertion fails, Python exits with an `AssertionError`.
