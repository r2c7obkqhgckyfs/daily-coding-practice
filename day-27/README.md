# Day 27: Pascal's Triangle

Given a number of rows, build Pascal's triangle: each row starts
and ends with 1, and every inner value is the sum of the two values
above it.

## Approach

Build row by row. Row `i` has `i + 1` entries, all seeded with 1 so
the edges are already correct; each inner entry is then filled from
the previous row as `prev[col - 1] + prev[col]`. A handy check: row
`i` sums to `2**i`. This is O(n^2) time and space for `n` rows.

## Run

```bash
python3 day-27/pascals_triangle.py
```

The script runs a few `assert` self-tests, then prints example results.
