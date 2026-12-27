"""Day 23: Merge Two Sorted Lists.

Given two lists sorted in ascending order, merge them into one
sorted list containing all elements from both.
"""


def merge_sorted(a: list[int], b: list[int]) -> list[int]:
    i = j = 0
    merged: list[int] = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            merged.append(a[i])
            i += 1
        else:
            merged.append(b[j])
            j += 1
    merged.extend(a[i:])
    merged.extend(b[j:])
    return merged


if __name__ == "__main__":
    cases = [
        ([1, 2, 4], [1, 3, 4], [1, 1, 2, 3, 4, 4]),
        ([], [], []),
        ([], [0], [0]),
        ([5], [], [5]),
        ([-3, -1, 2], [-2, 0, 2, 9], [-3, -2, -1, 0, 2, 2, 9]),
        ([1, 1, 1], [1, 1], [1, 1, 1, 1, 1]),
        (list(range(0, 20, 2)), list(range(1, 20, 2)), list(range(20))),
        ([10, 20, 30], [1, 2, 3], [1, 2, 3, 10, 20, 30]),
    ]
    for a, b, expected in cases:
        assert merge_sorted(a, b) == expected, (a, b)
    print(f"All {len(cases)} tests passed.")
    for a, b, _ in cases[:3]:
        print(f"{a} + {b} -> {merge_sorted(a, b)}")
