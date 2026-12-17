"""Day 16: Quick sort.

Sort a list by picking a pivot element, splitting the rest into
those smaller than the pivot and those greater or equal, then
recursively sorting each side.

Run it:
    python3 day-16/quick_sort.py
"""


def quick_sort(values: list) -> list:
    """Return a new list with the values sorted in ascending order."""
    if len(values) <= 1:
        return list(values)
    pivot = values[len(values) // 2]
    smaller = [v for v in values if v < pivot]
    equal = [v for v in values if v == pivot]
    larger = [v for v in values if v > pivot]
    return quick_sort(smaller) + equal + quick_sort(larger)


def main() -> None:
    numbers = [3, 6, 8, 10, 1, 2, 1]
    print(numbers, "->", quick_sort(numbers))


if __name__ == "__main__":
    assert quick_sort([]) == []
    assert quick_sort([1]) == [1]
    assert quick_sort([3, 1, 2]) == [1, 2, 3]
    assert quick_sort([3, 6, 8, 10, 1, 2, 1]) == [1, 1, 2, 3, 6, 8, 10]
    assert quick_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert quick_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]
    assert quick_sort([-3, 0, -1, 2]) == [-3, -1, 0, 2]
    assert quick_sort([7, 7, 7]) == [7, 7, 7]

    original = [4, 2, 5, 1, 3]
    assert quick_sort(original) == [1, 2, 3, 4, 5]
    assert original == [4, 2, 5, 1, 3]  # input is not modified

    print("All tests passed.")
    main()
