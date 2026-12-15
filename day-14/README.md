# Day 14: Maximum Subarray Sum

Find the contiguous subarray with the largest sum using Kadane's
algorithm: scan once, keeping the best sum of a subarray ending at the
current position (either extend it or restart here) and the best sum
seen so far.

- Time: O(n)
- Space: O(1)

Run `python max_subarray.py` to execute the built-in test cases.
