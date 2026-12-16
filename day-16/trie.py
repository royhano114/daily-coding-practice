"""Day 16: Trie (prefix tree).

A trie stores words character by character, so words that share a
prefix also share the path for that prefix. It supports inserting a
word, checking whether a whole word was inserted, checking whether
any inserted word starts with a prefix, and listing all words with a
given prefix (autocomplete).
"""


class _Node:
    __slots__ = ("children", "is_end")

    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    """A simple prefix tree for lowercase/any strings."""

    def __init__(self):
        self._root = _Node()
        self._size = 0

    def insert(self, word):
        node = self._root
        for ch in word:
            node = node.children.setdefault(ch, _Node())
        if not node.is_end:
            node.is_end = True
            self._size += 1

    def _walk(self, prefix):
        """Return the node at the end of prefix, or None if absent."""
        node = self._root
        for ch in prefix:
            node = node.children.get(ch)
            if node is None:
                return None
        return node

    def search(self, word):
        """True only if the exact word was inserted."""
        node = self._walk(word)
        return node is not None and node.is_end

    def starts_with(self, prefix):
        """True if any inserted word starts with prefix."""
        return self._walk(prefix) is not None

    def words_with_prefix(self, prefix):
        """All inserted words starting with prefix, sorted."""
        node = self._walk(prefix)
        if node is None:
            return []
        results = []

        def collect(current, path):
            if current.is_end:
                results.append(path)
            for ch in sorted(current.children):
                collect(current.children[ch], path + ch)

        collect(node, prefix)
        return results

    def __len__(self):
        return self._size

    def __contains__(self, word):
        return self.search(word)


def _self_test():
    trie = Trie()
    for word in ["apple", "app", "application", "banana", "band", "cat"]:
        trie.insert(word)
    trie.insert("apple")  # duplicate insert is a no-op

    assert len(trie) == 6
    assert trie.search("apple")
    assert trie.search("app")
    assert not trie.search("appl")      # prefix only, not a word
    assert not trie.search("apples")    # longer than any stored word
    assert not trie.search("dog")
    assert "banana" in trie
    assert "ban" not in trie

    assert trie.starts_with("app")
    assert trie.starts_with("ban")
    assert trie.starts_with("")         # empty prefix always matches
    assert not trie.starts_with("z")

    assert trie.words_with_prefix("app") == ["app", "apple", "application"]
    assert trie.words_with_prefix("ban") == ["banana", "band"]
    assert trie.words_with_prefix("cat") == ["cat"]
    assert trie.words_with_prefix("dog") == []
    assert trie.words_with_prefix("") == [
        "app", "apple", "application", "banana", "band", "cat",
    ]

    empty = Trie()
    assert len(empty) == 0
    assert not empty.search("anything")
    assert empty.words_with_prefix("a") == []

    print("All trie tests passed.")


if __name__ == "__main__":
    _self_test()
