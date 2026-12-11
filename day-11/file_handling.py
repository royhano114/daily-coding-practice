"""Day 11: file handling.

Read and write plain-text files, and summarize their contents:
how many lines, words and characters they hold, and the longest line.

Usage: python3 day-11/file_handling.py
"""

from pathlib import Path


def count_stats(text: str) -> dict:
    """Return line, word and character counts for *text*.

    Lines are counted by splitting on newlines; a trailing newline
    does not create an extra empty line. Words are split on
    whitespace.
    """
    lines = text.splitlines()
    words = text.split()
    return {
        "lines": len(lines),
        "words": len(words),
        "chars": len(text),
        "longest_line": max((len(line) for line in lines), default=0),
    }


def summarize_file(path: str | Path) -> dict:
    """Read the text file at *path* and return its stats."""
    text = Path(path).read_text(encoding="utf-8")
    return count_stats(text)


def write_summary(source: str | Path, destination: str | Path) -> dict:
    """Write a one-line-per-stat summary of *source* to *destination*.

    Returns the stats dict that was written.
    """
    stats = summarize_file(source)
    lines = [
        f"lines: {stats['lines']}",
        f"words: {stats['words']}",
        f"chars: {stats['chars']}",
        f"longest_line: {stats['longest_line']}",
    ]
    Path(destination).write_text("\n".join(lines) + "\n", encoding="utf-8")
    return stats


def main() -> None:
    sample = "hello world\nfoo bar baz\n"
    print(count_stats(sample))
    print(write_summary.__name__, "writes a stats file for a text file")


if __name__ == "__main__":
    main()


# Self-tests.
assert count_stats("") == {
    "lines": 0,
    "words": 0,
    "chars": 0,
    "longest_line": 0,
}
assert count_stats("hello world\n") == {
    "lines": 1,
    "words": 2,
    "chars": 12,
    "longest_line": 11,
}
assert count_stats("one\ntwo three\nfour") == {
    "lines": 3,
    "words": 4,
    "chars": 18,
    "longest_line": 9,
}
assert count_stats("  spaced   out  ")["words"] == 2

import tempfile

with tempfile.TemporaryDirectory() as tmp:
    source = Path(tmp) / "sample.txt"
    source.write_text("alpha beta\n gamma\n", encoding="utf-8")
    assert summarize_file(source) == {
        "lines": 2,
        "words": 3,
        "chars": 18,
        "longest_line": 10,
    }
    destination = Path(tmp) / "summary.txt"
    stats = write_summary(source, destination)
    assert stats["lines"] == 2
    assert destination.read_text(encoding="utf-8") == (
        "lines: 2\nwords: 3\nchars: 18\nlongest_line: 10\n"
    )
