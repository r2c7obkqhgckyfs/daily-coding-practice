"""Day 4: Bubble sort.

Sort a list of numbers in ascending order by repeatedly
swapping adjacent out-of-order elements.

Run it:
    python3 day-04/bubble_sort.py
"""


def bubble_sort(values: list[int]) -> list[int]:
    """Return a new list with the elements of values in ascending order."""
    result = list(values)
    n = len(result)
    for end in range(n, 1, -1):
        swapped = False
        for i in range(end - 1):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True
        if not swapped:
            break
    return result


def main() -> None:
    examples = [
        [5, 2, 9, 1, 7],
        [3, 3, 1, 2],
        [1, 2, 3, 4],
        [9, 8, 7, 6, 5],
    ]
    for example in examples:
        print(f"{example} -> {bubble_sort(example)}")


if __name__ == "__main__":
    assert bubble_sort([5, 2, 9, 1, 7]) == [1, 2, 5, 7, 9]
    assert bubble_sort([3, 3, 1, 2]) == [1, 2, 3, 3]
    assert bubble_sort([1, 2, 3, 4]) == [1, 2, 3, 4]
    assert bubble_sort([9, 8, 7, 6, 5]) == [5, 6, 7, 8, 9]
    assert bubble_sort([]) == []
    assert bubble_sort([42]) == [42]
    print("All tests passed.")
    main()
