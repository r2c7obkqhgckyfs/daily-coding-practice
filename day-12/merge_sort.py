"""Day 12: Merge sort.

Sort a list by splitting it in half, sorting each half, then
merging the two sorted halves back together. Runs in O(n log n)
time, much faster than bubble sort on larger inputs.

Run it:
    python3 day-12/merge_sort.py
"""


def merge(left: list[int], right: list[int]) -> list[int]:
    """Merge two sorted lists into one sorted list."""
    merged: list[int] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def merge_sort(values: list[int]) -> list[int]:
    """Return a sorted copy of values (the input is not modified)."""
    if len(values) <= 1:
        return list(values)
    mid = len(values) // 2
    left = merge_sort(values[:mid])
    right = merge_sort(values[mid:])
    return merge(left, right)


def main() -> None:
    values = [38, 27, 43, 3, 9, 82, 10]
    print(values, "->", merge_sort(values))


if __name__ == "__main__":
    assert merge_sort([]) == []
    assert merge_sort([1]) == [1]
    assert merge_sort([3, 1, 2]) == [1, 2, 3]
    assert merge_sort([38, 27, 43, 3, 9, 82, 10]) == [3, 9, 10, 27, 38, 43, 82]
    assert merge_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert merge_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]
    assert merge_sort([2, 2, 1, 1]) == [1, 1, 2, 2]
    original = [3, 1, 2]
    merge_sort(original)
    assert original == [3, 1, 2]
    print("All tests passed.")
    main()
