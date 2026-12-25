# Day 21: Valid Parentheses

Given a string containing only `()[]{}`, decide whether the brackets
are correctly matched and nested.

## Approach

Scan left to right with a stack: push opening brackets; for a closing
bracket, the top of the stack must be its matching opener, otherwise
the string is invalid. The string is valid only if the stack ends empty.

This runs in O(n) time and O(n) worst-case extra space.

## Run

```bash
python3 day-21/valid_parentheses.py
```

The script runs a few `assert` self-tests, then prints example results.
