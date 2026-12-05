"""Day 5: word frequency.

Count how often each word appears in a piece of text, ignoring case
and surrounding punctuation. Words are maximal runs of letters,
digits and internal apostrophes (so "don't" stays one word).

Usage: python3 day-05/word_frequency.py
"""

import re

_WORD = re.compile(r"[a-z0-9']+")


def count_words(text: str) -> dict[str, int]:
    """Return a mapping of each word in *text* to its occurrence count."""
    counts: dict[str, int] = {}
    for word in _WORD.findall(text.lower()):
        word = word.strip("'")
        if not word:
            continue
        counts[word] = counts.get(word, 0) + 1
    return counts


def most_common(counts: dict[str, int]) -> tuple[str, int] | None:
    """Return the (word, count) pair with the highest count, or None."""
    if not counts:
        return None
    return max(counts.items(), key=lambda item: item[1])


def main() -> None:
    sample = "The cat sat on the mat. The cat slept, and the dog barked!"
    counts = count_words(sample)
    print(count_words.__name__, "->", counts)
    print("most common:", most_common(counts))


if __name__ == "__main__":
    main()


# Self-tests.
assert count_words("") == {}
assert count_words("one two three") == {"one": 1, "two": 1, "three": 1}
assert count_words("Cat cat CAT") == {"cat": 3}
assert count_words("Hello, hello... world!") == {"hello": 2, "world": 1}
assert count_words("don't stop, don't quit") == {"don't": 2, "stop": 1, "quit": 1}
assert count_words("42 42 seven") == {"42": 2, "seven": 1}
assert count_words("... !!!") == {}
assert most_common({}) is None
assert most_common({"a": 1, "b": 3, "c": 2}) == ("b", 3)
assert most_common(count_words("the cat sat on the mat the cat")) == ("the", 3)
