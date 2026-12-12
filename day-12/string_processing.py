"""Day 12: string processing.

Three small string exercises: checking anagrams, finding the first
non-repeating character, and run-length encoding.

Usage: python3 day-12/string_processing.py
"""

from collections import Counter


def _normalize(text: str) -> str:
    """Lowercase *text* and drop everything that is not a letter or digit."""
    return "".join(char for char in text.lower() if char.isalnum())


def is_anagram(first: str, second: str) -> bool:
    """Return True when two strings use the same characters.

    Case, spaces and punctuation are ignored, so "Dormitory" is an
    anagram of "dirty room".
    """
    return Counter(_normalize(first)) == Counter(_normalize(second))


def first_unique_char(text: str) -> str | None:
    """Return the first character that occurs once, or None."""
    counts = Counter(text)
    for char in text:
        if counts[char] == 1:
            return char
    return None


def run_length_encode(text: str) -> str:
    """Encode runs of the same character as char + count.

    "aaabbc" becomes "a3b2c1". The empty string stays empty.
    """
    if not text:
        return ""
    parts = []
    current = text[0]
    count = 1
    for char in text[1:]:
        if char == current:
            count += 1
        else:
            parts.append(f"{current}{count}")
            current, count = char, 1
    parts.append(f"{current}{count}")
    return "".join(parts)


def main() -> None:
    print("is_anagram('Dormitory', 'dirty room') =",
          is_anagram("Dormitory", "dirty room"))
    print("first_unique_char('aabbcdd') =", first_unique_char("aabbcdd"))
    print("run_length_encode('aaabbc') =", run_length_encode("aaabbc"))


if __name__ == "__main__":
    main()


# Self-tests.
assert is_anagram("listen", "silent") is True
assert is_anagram("Dormitory", "dirty room") is True
assert is_anagram("hello", "world") is False
assert is_anagram("", "") is True
assert is_anagram("a", "aa") is False
assert is_anagram("A1!", "1a") is True

assert first_unique_char("aabbcdd") == "c"
assert first_unique_char("leetcode") == "l"
assert first_unique_char("aabb") is None
assert first_unique_char("") is None
assert first_unique_char("x") == "x"

assert run_length_encode("") == ""
assert run_length_encode("a") == "a1"
assert run_length_encode("aaabbc") == "a3b2c1"
assert run_length_encode("abc") == "a1b1c1"
assert run_length_encode("aaaaaaaaaa") == "a10"
