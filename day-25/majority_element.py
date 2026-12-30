"""Day 25: Majority Element.

Given a list of integers where one element appears more than half
the time, find that majority element.
"""


def majority_element(nums: list[int]) -> int:
    candidate = nums[0]
    count = 0
    for value in nums:
        if count == 0:
            candidate = value
        count += 1 if value == candidate else -1
    return candidate


if __name__ == "__main__":
    cases = [
        ([3, 2, 3], 3),
        ([2, 2, 1, 1, 1, 2, 2], 2),
        ([1], 1),
        ([5, 5, 5, 1, 2], 5),
        ([-1, -1, 2], -1),
        ([0, 0, 1, 0, 2, 0, 0], 0),
        ([7, 8, 7, 7, 8, 7, 7], 7),
        ([10, 20, 10, 10, 20, 10, 10], 10),
    ]
    for nums, expected in cases:
        assert majority_element(nums) == expected, nums
    print(f"All {len(cases)} tests passed.")
    for nums, _ in cases[:3]:
        print(f"{nums} -> majority element {majority_element(nums)}")
