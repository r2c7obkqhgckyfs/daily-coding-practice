# Day 10: Linked List

A minimal singly linked list in Python.

## Approach

- Each `Node` stores a value and a reference to the next node.
- The `LinkedList` keeps only the head node; every operation walks
  the chain from the head.
- `prepend` is O(1) because the new node becomes the head.
- `append`, `contains`, `delete` and `len` are O(n) because they may
  walk the whole chain.
- `delete` removes the first matching value and reports whether
  anything was removed, handling the head as a special case.

## Run

```bash
python3 day-10/linked_list.py
```

The script runs a few `assert` self-tests, then prints a small demo
and `all tests passed`.
