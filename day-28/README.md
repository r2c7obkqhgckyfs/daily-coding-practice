# Day 28: Move Zeroes

Given a list of integers, move all zeroes to the end while keeping
the relative order of the non-zero elements.

## Approach

Collect the non-zero values first, in their original order, then pad
the tail with as many zeroes as were removed. This is O(n) time and
O(n) space, and it leaves the input list untouched.

## Run

```bash
python3 day-28/move_zeroes.py
```

The script runs a few `assert` self-tests, then prints an example result.
