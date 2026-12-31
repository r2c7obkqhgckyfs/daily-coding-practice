"""Day 26: Single Number.

Given a list of integers where every element appears twice except
for one, find that single element.
"""


def single_number(nums: list[int]) -> int:
    result = 0
    for value in nums:
        result ^= value
    return result


if __name__ == "__main__":
    cases = [
        ([2, 2, 1], 1),
        ([4, 1, 2, 1, 2], 4),
        ([1], 1),
        ([-1, -1, -2], -2),
        ([0, 3, 3], 0),
        ([7, 7, 9], 9),
        ([10, 20, 10, 30, 20], 30),
        ([5, 6, 5], 6),
    ]
    for nums, expected in cases:
        assert single_number(nums) == expected, nums
    print(f"All {len(cases)} tests passed.")
    for nums, _ in cases[:3]:
        print(f"{nums} -> single number {single_number(nums)}")
