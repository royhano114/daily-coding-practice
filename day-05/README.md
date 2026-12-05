# Day 5 — Word frequency

- Date: 2026-12-05
- Theme: 词频统计 (word frequency)
- File: `word_frequency.py`

## Approach

`count_words(text)` lowercases the text and finds words with a
regular expression: maximal runs of letters, digits and internal
apostrophes, so `"don't"` stays one word while surrounding punctuation
(`.`, `,`, `!`, …) is ignored. Each word is tallied in a dictionary
(`dict[str, int]`), the classic dictionary-counting pattern.
`most_common(counts)` returns the `(word, count)` pair with the
highest count, or `None` for an empty input.

## Run

From the repository root:

```bash
python3 day-05/word_frequency.py
```

Running the file also executes the `assert` self-tests at the bottom:
empty text, punctuation-only text, case-insensitivity (`Cat cat CAT`
counts as one word), apostrophes, numbers, and `most_common` on an
empty dictionary. If any assertion fails, Python exits with an
`AssertionError`.
