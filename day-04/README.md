# Day 4 — Bubble Sort

Date: 2026-12-05

A small Python exercise: sort a list of numbers in ascending order
with bubble sort — repeatedly step through the list and swap adjacent
elements that are out of order, until one full pass makes no swaps.

## How it works

`bubble_sort(values)` copies the input list, then runs up to `n` passes.
Each pass bubbles the largest remaining element to the end of the
unsorted part. The `swapped` flag stops early when the list is already
sorted. The input list is left unchanged; a new sorted list is returned.

## Run it

```sh
python3 day-04/bubble_sort.py
```

The script first runs a set of `assert` self-tests (passing prints
`All tests passed.`), then sorts a few example lists.
