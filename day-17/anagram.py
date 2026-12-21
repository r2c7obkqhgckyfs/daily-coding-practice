"""Day 17: anagram check.

Two strings are anagrams if they use exactly the same letters with the
same counts, ignoring case and non-letter characters (spaces, punctuation).
"""


def normalize(text: str) -> str:
    """Keep only letters, lowercased."""
    return "".join(ch.lower() for ch in text if ch.isalpha())


def is_anagram(first: str, second: str) -> bool:
    """Return True if `first` and `second` are anagrams of each other."""
    a, b = normalize(first), normalize(second)
    if len(a) != len(b):
        return False
    counts: dict[str, int] = {}
    for ch in a:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in b:
        if counts.get(ch, 0) == 0:
            return False
        counts[ch] -= 1
    return True


if __name__ == "__main__":
    assert is_anagram("listen", "silent")
    assert is_anagram("Dormitory", "dirty room")
    assert is_anagram("a gentleman", "elegant man")
    assert not is_anagram("hello", "world")
    assert not is_anagram("abc", "abcc")
    assert not is_anagram("aab", "abb")
    assert is_anagram("", "")
    print("listen / silent ->", is_anagram("listen", "silent"))
    print("hello / world   ->", is_anagram("hello", "world"))
    print("All tests passed.")
