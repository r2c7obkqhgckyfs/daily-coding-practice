"""Day 6: Word count with a dictionary.

Count how many times each word appears in a piece of text,
ignoring case and punctuation.

Run it:
    python3 day-06/word_count.py
"""

import re


def word_count(text: str) -> dict[str, int]:
    """Return a mapping of each word in text to its number of occurrences."""
    words = re.findall(r"[a-z0-9]+", text.lower())
    counts: dict[str, int] = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts


def most_common(text: str, n: int = 3) -> list[tuple[str, int]]:
    """Return the n most frequent words, most frequent first."""
    counts = word_count(text)
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:n]


def main() -> None:
    text = "the quick brown fox jumps over the lazy dog, the dog barks"
    print(word_count(text))
    print(most_common(text))


if __name__ == "__main__":
    assert word_count("a a b") == {"a": 2, "b": 1}
    assert word_count("Hello, hello! HELLO?") == {"hello": 3}
    assert word_count("") == {}
    assert word_count("one two three") == {"one": 1, "two": 1, "three": 1}
    assert most_common("a a a b b c", 2) == [("a", 3), ("b", 2)]
    assert most_common("x y z", 5) == [("x", 1), ("y", 1), ("z", 1)]
    print("All tests passed.")
    main()
