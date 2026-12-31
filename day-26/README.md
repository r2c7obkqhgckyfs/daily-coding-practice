# Day 26: Single Number

Given a list of integers where every element appears twice except
for one, find that single element.

## Approach

XOR every value into an accumulator starting at 0. XOR is its own
inverse (`x ^ x == 0`) and order does not matter, so each pair
cancels out and only the unpaired value remains. This is O(n) time
and O(1) extra space, with no hash set needed.

## Run

```bash
python3 day-26/single_number.py
```

The script runs a few `assert` self-tests, then prints example results.
