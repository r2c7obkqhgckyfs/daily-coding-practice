"""Day 10: singly linked list.

A minimal linked list with append, prepend, search, delete and
conversion back to a Python list. Each node holds a value and a
reference to the next node; the list itself only keeps the head.
"""


class Node:
    __slots__ = ("value", "next")

    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class LinkedList:
    def __init__(self, values=()):
        self.head = None
        for value in values:
            self.append(value)

    def append(self, value):
        """Add a value at the end. O(n): walk to the last node."""
        node = Node(value)
        if self.head is None:
            self.head = node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = node

    def prepend(self, value):
        """Add a value at the front. O(1)."""
        self.head = Node(value, self.head)

    def contains(self, value):
        current = self.head
        while current is not None:
            if current.value == value:
                return True
            current = current.next
        return False

    def delete(self, value):
        """Remove the first node holding value. Return True if removed."""
        if self.head is None:
            return False
        if self.head.value == value:
            self.head = self.head.next
            return True
        current = self.head
        while current.next is not None:
            if current.next.value == value:
                current.next = current.next.next
                return True
            current = current.next
        return False

    def to_list(self):
        values = []
        current = self.head
        while current is not None:
            values.append(current.value)
            current = current.next
        return values

    def __len__(self):
        count = 0
        current = self.head
        while current is not None:
            count += 1
            current = current.next
        return count


def _self_test():
    empty = LinkedList()
    assert empty.to_list() == []
    assert len(empty) == 0
    assert not empty.contains(1)
    assert empty.delete(1) is False

    numbers = LinkedList([1, 2, 3])
    assert numbers.to_list() == [1, 2, 3]
    assert len(numbers) == 3

    numbers.prepend(0)
    numbers.append(4)
    assert numbers.to_list() == [0, 1, 2, 3, 4]
    assert numbers.contains(3)
    assert not numbers.contains(99)

    assert numbers.delete(0) is True   # head
    assert numbers.delete(4) is True   # tail
    assert numbers.delete(2) is True   # middle
    assert numbers.delete(42) is False
    assert numbers.to_list() == [1, 3]
    assert len(numbers) == 2


if __name__ == "__main__":
    _self_test()
    demo = LinkedList([10, 20, 30])
    demo.prepend(5)
    demo.append(40)
    demo.delete(20)
    print(demo.to_list())
    print("all tests passed")
