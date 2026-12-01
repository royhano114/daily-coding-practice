"""Day 1: palindrome check.

A string is a palindrome if it reads the same forwards and backwards,
ignoring case and non-alphanumeric characters.

Examples: "racecar", "RaceCar", "A man, a plan, a canal: Panama".
"""


def is_palindrome(text: str) -> bool:
    """Return True if *text* is a palindrome under the rule above."""
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


def main() -> None:
    examples = [
        "racecar",
        "RaceCar",
        "A man, a plan, a canal: Panama",
        "hello",
        "12321",
    ]
    for example in examples:
        print(f"{example!r}: {is_palindrome(example)}")


if __name__ == "__main__":
    main()


# Self-tests.
assert is_palindrome("racecar")
assert is_palindrome("RaceCar")
assert is_palindrome("A man, a plan, a canal: Panama")
assert is_palindrome("")
assert is_palindrome("a")
assert is_palindrome("12321")
assert not is_palindrome("hello")
assert not is_palindrome("12345")
