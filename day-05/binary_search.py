"""Day 5: Binary search.

Find the position of a target value in a sorted list,
or report that it is not there.

Run it:
    python3 day-05/binary_search.py
"""


def binary_search(values: list[int], target: int) -> int:
    """Return the index of target in sorted values, or -1 if absent."""
    low, high = 0, len(values) - 1
    while low <= high:
        mid = (low + high) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def main() -> None:
    values = [1, 3, 5, 7, 9, 11, 13]
    for target in [7, 1, 13, 4, 0, 20]:
        print(f"search {target} in {values} -> {binary_search(values, target)}")


if __name__ == "__main__":
    assert binary_search([1, 3, 5, 7, 9, 11, 13], 7) == 3
    assert binary_search([1, 3, 5, 7, 9, 11, 13], 1) == 0
    assert binary_search([1, 3, 5, 7, 9, 11, 13], 13) == 6
    assert binary_search([1, 3, 5, 7, 9, 11, 13], 4) == -1
    assert binary_search([1, 3, 5, 7, 9, 11, 13], 0) == -1
    assert binary_search([1, 3, 5, 7, 9, 11, 13], 20) == -1
    assert binary_search([], 5) == -1
    assert binary_search([42], 42) == 0
    assert binary_search([42], 7) == -1
    print("All tests passed.")
    main()
