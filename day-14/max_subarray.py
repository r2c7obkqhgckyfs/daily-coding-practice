"""Day 14: Maximum subarray sum (Kadane's algorithm).

Given a list of integers, find the contiguous subarray with the
largest sum and return that sum. Runs in O(n) time and O(1) space.
"""


def max_subarray(nums: list[int]) -> int:
    """Return the largest sum of any contiguous subarray of ``nums``.

    Raises ValueError for an empty list, since no subarray exists.
    """
    if not nums:
        raise ValueError("nums must not be empty")

    best = current = nums[0]
    for value in nums[1:]:
        # Either extend the current subarray or start a new one here.
        current = max(value, current + value)
        best = max(best, current)
    return best


if __name__ == "__main__":
    cases = [
        ([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6),  # [4, -1, 2, 1]
        ([1], 1),
        ([5, 4, -1, 7, 8], 23),
        ([-3, -1, -2], -1),  # all negative: pick the least negative
        ([2, -1, 2], 3),
    ]
    for nums, expected in cases:
        result = max_subarray(nums)
        assert result == expected, f"max_subarray({nums}) = {result}, expected {expected}"
        print(f"max_subarray({nums}) = {result}")
    print("All tests passed.")
