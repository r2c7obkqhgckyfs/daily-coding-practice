"""Day 18: First non-repeating character.

Return the first character in a string that appears exactly once,
or None if every character repeats (or the string is empty).
"""


def first_unique(text):
    counts = {}
    for ch in text:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in text:
        if counts[ch] == 1:
            return ch
    return None


if __name__ == "__main__":
    assert first_unique("leetcode") == "l"
    assert first_unique("loveleetcode") == "v"
    assert first_unique("aabb") is None
    assert first_unique("") is None
    assert first_unique("z") == "z"
    assert first_unique("aabbcdd") == "c"
    print("all tests passed")
