# Day 12 — Merge Sort

Date: 2026-12-13

A small Python exercise: sort a list by splitting it in half,
sorting each half, and merging the halves back together.

## How it works

`merge_sort(values)` returns a sorted copy of the list. Lists of
length 0 or 1 are already sorted. Anything longer is split at the
midpoint, each half is sorted recursively, and `merge` walks both
sorted halves at once, always taking the smaller front element.
Whatever is left over in either half is appended at the end.

Each level of splitting touches every element once, and there are
log n levels, so the total running time is O(n log n).

## Run it

```sh
python3 day-12/merge_sort.py
```

The script first runs a set of `assert` self-tests (passing prints
`All tests passed.`), then sorts an example list.
