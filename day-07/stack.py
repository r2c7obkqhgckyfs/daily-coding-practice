"""Day 7: Stack and balanced parentheses.

A stack is a last-in, first-out (LIFO) collection: push adds to the
top, pop removes from the top. One classic use is checking whether
brackets in a string are balanced.

Run it:
    python3 day-07/stack.py
"""


class Stack:
    """A simple LIFO stack backed by a list."""

    def __init__(self) -> None:
        self._items: list = []

    def push(self, item) -> None:
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek at empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        return not self._items

    def __len__(self) -> int:
        return len(self._items)


def is_balanced(text: str) -> bool:
    """Return True when every opener in text has a matching closer."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = Stack()
    for char in text:
        if char in "([{":
            stack.push(char)
        elif char in pairs:
            if stack.is_empty() or stack.pop() != pairs[char]:
                return False
    return stack.is_empty()


def main() -> None:
    for text in ["(a + b) * [c - d]", "([)]", "((()", "no brackets", "{[()]}"]:
        print(f"{text!r} -> {is_balanced(text)}")


if __name__ == "__main__":
    stack = Stack()
    assert stack.is_empty()
    stack.push(1)
    stack.push(2)
    assert len(stack) == 2
    assert stack.peek() == 2
    assert stack.pop() == 2
    assert stack.pop() == 1
    assert stack.is_empty()
    try:
        stack.pop()
    except IndexError:
        pass
    else:
        raise AssertionError("pop from empty stack should raise")

    assert is_balanced("(a + b) * [c - d]") is True
    assert is_balanced("{[()]}") is True
    assert is_balanced("no brackets") is True
    assert is_balanced("([)]") is False
    assert is_balanced("((()") is False
    assert is_balanced(")()(") is False
    assert is_balanced("") is True
    print("All tests passed.")
    main()
