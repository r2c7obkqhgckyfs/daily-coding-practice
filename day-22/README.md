# Day 22: Climbing Stairs

You climb a staircase with `n` steps, taking 1 or 2 steps at a time.
Count how many distinct ways there are to reach the top.

## Approach

The last move is either a 1-step from `n-1` or a 2-step from `n-2`, so
`ways(n) = ways(n-1) + ways(n-2)` — the Fibonacci recurrence. Keeping
only the last two values gives O(n) time and O(1) extra space.

## Run

```bash
python3 day-22/climbing_stairs.py
```

The script runs a few `assert` self-tests, then prints example results.
