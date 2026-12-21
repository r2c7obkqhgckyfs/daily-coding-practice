# Day 17: Anagram Check

Check whether two strings are anagrams: same letters, same counts,
ignoring case and non-letter characters such as spaces.

## Approach

1. Normalize both strings: keep only letters, lowercased.
2. If the lengths differ, they cannot be anagrams.
3. Count letter frequencies of the first string in a dict, then
   decrement while scanning the second; a missing or exhausted
   letter means "not an anagram".

Runs in O(n) time and O(k) extra space, where k is the alphabet size.

## Run

```bash
python3 day-17/anagram.py
```

The script runs a few `assert` self-tests, then prints example results.
