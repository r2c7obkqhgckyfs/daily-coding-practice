# Day 16 — Quick Sort

Date: 2026-12-17

A small Python exercise: sort a list with the quick sort algorithm.

## How it works

`quick_sort(values)` picks the middle element as a pivot and splits
the list into three parts: values smaller than the pivot, values
equal to it, and values larger than it. The smaller and larger
parts are sorted recursively and joined around the equal part.
Lists of length 0 or 1 are already sorted. The input list is not
modified; a new sorted list is returned. Average running time is
O(n log n).

## Run it

```sh
python3 day-16/quick_sort.py
```

The script first runs a set of `assert` self-tests (passing prints
`All tests passed.`), then sorts an example list.
