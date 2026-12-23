# Day 19: Roman Numeral to Integer

Convert a Roman numeral string (`I`, `V`, `X`, `L`, `C`, `D`, `M`)
to an integer. A smaller symbol before a larger one is subtracted
(`IV = 4`, `IX = 9`); otherwise symbols are added.

## Approach

1. Scan the string from right to left, remembering the largest
   symbol value seen so far.
2. If the current symbol is smaller than that maximum, subtract it;
   otherwise add it and update the maximum.

One pass, so O(n) time and O(1) extra space.

## Run

```bash
python3 day-19/roman_to_int.py
```

The script runs a few `assert` self-tests, then prints example results.
