# Day 18: First Non-Repeating Character

Find the first character in a string that appears exactly once,
or return `None` if there is no such character.

## Approach

1. Count how often each character appears in a dict.
2. Scan the string again in order and return the first character
   whose count is 1.

Two linear passes, so O(n) time and O(k) extra space for k
distinct characters.

## Run

```bash
python3 day-18/first_unique.py
```
