# Day 20: Longest Common Prefix

Given a list of strings, return the longest prefix shared by all of
them, or an empty string when there is none.

## Approach

1. Start with the first string as the candidate prefix.
2. For each remaining string, trim the candidate from the right until
   that string starts with it.
3. If the candidate becomes empty, there is no common prefix.

In the worst case this scans O(n * m) characters for n strings of
length up to m, and uses O(1) extra space besides the result.

## Run

```bash
python3 day-20/longest_common_prefix.py
```

The script runs a few `assert` self-tests, then prints example results.
