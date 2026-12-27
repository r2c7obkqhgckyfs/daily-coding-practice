# Day 23: Merge Two Sorted Lists

Given two lists sorted in ascending order, merge them into one
sorted list containing all elements from both.

## Approach

Two pointers walk both lists; at each step take the smaller head
element (ties go to the first list, keeping the merge stable).
When one list runs out, append the rest of the other. This is
O(n + m) time and O(n + m) space for the result.

## Run

```bash
python3 day-23/merge_sorted_lists.py
```

The script runs a few `assert` self-tests, then prints example results.
