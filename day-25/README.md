# Day 25: Majority Element

Given a list of integers where one element appears more than half
the time, find that majority element.

## Approach

Boyer-Moore majority vote: keep a `candidate` and a `count`. When the
count hits zero, take the current value as the new candidate; then
increment the count for matches and decrement it for mismatches.
Because the majority element outnumbers everything else combined, it
is the candidate left standing at the end. This is O(n) time and
O(1) extra space, with no hash map needed.

## Run

```bash
python3 day-25/majority_element.py
```

The script runs a few `assert` self-tests, then prints example results.
