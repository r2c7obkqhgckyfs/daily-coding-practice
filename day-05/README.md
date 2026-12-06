# Day 5 — Binary Search

Date: 2026-12-06

A small Python exercise: find a target value in a sorted list with
binary search, in O(log n) time instead of scanning every element.

## How it works

`binary_search(values, target)` keeps a `low` / `high` window into the
sorted list and looks at the middle element each round:

- middle equals the target → return its index;
- middle is smaller → the target must be in the right half;
- middle is larger → the target must be in the left half.

The window halves every round. If the window empties, the target is
not in the list and the function returns `-1`.

## Run it

```sh
python3 day-05/binary_search.py
```

The script first runs a set of `assert` self-tests (passing prints
`All tests passed.`), then searches a few values in an example list.
