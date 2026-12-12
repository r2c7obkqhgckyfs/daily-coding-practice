# Day 11 — Two Sum

Date: 2026-12-12

A small Python exercise: find two numbers in a list that add up to
a target, in one pass with a hash table (dictionary).

## How it works

`two_sum(values, target)` walks the list once, remembering each
value and its index in a dictionary. For the current value it needs
the complement `target - value`: if that complement was already
seen, the pair is found and both indices are returned. Otherwise
the current value is stored and the scan continues. No pair by the
end means `None`.

Trading a little memory for speed: the dictionary lookup is O(1),
so the whole search is O(n) instead of checking every pair.

## Run it

```sh
python3 day-11/two_sum.py
```

The script first runs a set of `assert` self-tests (passing prints
`All tests passed.`), then prints a few example results.
