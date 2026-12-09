# Day 8 — Recursion

Date: 2026-12-09

A small Python exercise: solve problems by breaking them into
smaller copies of the same problem, until a base case is reached.

## How it works

- `factorial(n)` returns `n!`: the base case is `n <= 1` → 1,
  otherwise it returns `n * factorial(n - 1)`.
- `fibonacci(n)` returns the n-th Fibonacci number (0-indexed).
  Plain recursion here would be exponential, so the function is
  decorated with `@lru_cache` to remember results already computed.
- `recursive_sum(values)` adds a list by taking its first element
  plus the sum of the rest; an empty list sums to 0.

Negative inputs raise `ValueError` in both `factorial` and
`fibonacci`.

## Run it

```sh
python3 day-08/recursion.py
```

The script first runs a set of `assert` self-tests (passing prints
`All tests passed.`), then prints a few example results.
