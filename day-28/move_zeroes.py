"""Day 28: Move Zeroes.

Given a list of integers, move all zeroes to the end while keeping
the relative order of the non-zero elements.
"""


def move_zeroes(nums: list[int]) -> list[int]:
    result = [n for n in nums if n != 0]
    result.extend([0] * (len(nums) - len(result)))
    return result


if __name__ == "__main__":
    cases = [
        ([0, 1, 0, 3, 12], [1, 3, 12, 0, 0]),
        ([0], [0]),
        ([], []),
        ([1, 2, 3], [1, 2, 3]),
        ([0, 0, 0], [0, 0, 0]),
        ([0, 0, 1], [1, 0, 0]),
        ([-1, 0, -2, 0, 3], [-1, -2, 3, 0, 0]),
        ([4, 0, 5, 0, 0, 6], [4, 5, 6, 0, 0, 0]),
    ]
    for nums, expected in cases:
        assert move_zeroes(nums) == expected, nums
    print(f"All {len(cases)} tests passed.")
    print(move_zeroes([0, 1, 0, 3, 12]))
