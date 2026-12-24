"""Day 20: Longest Common Prefix.

Given a list of strings, return the longest prefix shared by all of
them, or an empty string when there is none.
"""


def longest_common_prefix(words: list[str]) -> str:
    if not words:
        return ""

    prefix = words[0]
    for word in words[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix


if __name__ == "__main__":
    cases = [
        (["flower", "flow", "flight"], "fl"),
        (["dog", "racecar", "car"], ""),
        (["interspecies", "interstellar", "interstate"], "inters"),
        (["python"], "python"),
        (["", "abc"], ""),
        ([], ""),
        (["same", "same", "same"], "same"),
    ]
    for words, expected in cases:
        result = longest_common_prefix(words)
        assert result == expected, (words, result, expected)
        print(f"{words} -> {result!r}")
    print("All tests passed.")
