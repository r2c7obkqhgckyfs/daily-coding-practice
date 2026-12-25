"""Day 21: Valid Parentheses.

Given a string containing only ()[]{} characters, decide whether the
brackets are correctly matched and nested.
"""


def is_valid(s: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            return False
    return not stack


if __name__ == "__main__":
    cases = [
        ("()", True),
        ("()[]{}", True),
        ("(]", False),
        ("([)]", False),
        ("{[]}", True),
        ("", True),
        ("(", False),
        (")(", False),
    ]
    for text, expected in cases:
        assert is_valid(text) is expected, text
    print(f"All {len(cases)} tests passed.")
    for text, _ in cases[:5]:
        print(f"{text!r}: {is_valid(text)}")
