"""Day 11: Two sum with a hash table.

Given a list of numbers and a target, find the two numbers that add
up to the target. A dictionary of values already seen turns the
brute-force O(n^2) scan into a single O(n) pass.

Run it:
    python3 day-11/two_sum.py
"""


def two_sum(values: list[int], target: int) -> tuple[int, int] | None:
    """Return indices (i, j), i < j, with values[i] + values[j] == target.

    Return None when no such pair exists.
    """
    seen: dict[int, int] = {}
    for index, value in enumerate(values):
        complement = target - value
        if complement in seen:
            return (seen[complement], index)
        seen[value] = index
    return None


def main() -> None:
    print(two_sum([2, 7, 11, 15], 9))
    print(two_sum([3, 2, 4], 6))
    print(two_sum([1, 2, 3], 100))


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum([3, 2, 4], 6) == (1, 2)
    assert two_sum([3, 3], 6) == (0, 1)
    assert two_sum([-1, 5, 3], 4) == (0, 1)
    assert two_sum([1, 2, 3], 100) is None
    assert two_sum([], 0) is None
    assert two_sum([5], 5) is None
    print("All tests passed.")
    main()
