"""Day 19: Roman Numeral to Integer.

Convert a Roman numeral string (I, V, X, L, C, D, M) to an integer.
A smaller symbol before a larger one is subtracted (IV = 4, IX = 9);
otherwise symbols are added.
"""

VALUES = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def roman_to_int(s: str) -> int:
    total = 0
    prev = 0
    for ch in reversed(s.strip().upper()):
        if ch not in VALUES:
            raise ValueError(f"invalid Roman numeral character: {ch!r}")
        value = VALUES[ch]
        if value < prev:
            total -= value
        else:
            total += value
            prev = value
    return total


if __name__ == "__main__":
    cases = [
        ("I", 1),
        ("III", 3),
        ("IV", 4),
        ("IX", 9),
        ("LVIII", 58),
        ("MCMXCIV", 1994),
        ("MMXXVI", 2026),
    ]
    for text, expected in cases:
        result = roman_to_int(text)
        assert result == expected, (text, result, expected)
        print(f"{text} -> {result}")
    print("All tests passed.")
