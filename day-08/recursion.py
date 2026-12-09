"""Day 8: Recursion.

Solve small problems by breaking them into smaller copies of the
same problem, until a base case is reached: factorial, Fibonacci
numbers (with memoization), and summing a list.

Run it:
    python3 day-08/recursion.py
"""

from functools import lru_cache


def factorial(n: int) -> int:
    """Return n! — the product of all positive integers up to n."""
    if n < 0:
        raise ValueError("factorial is not defined for negative numbers")
    if n <= 1:
        return 1
    return n * factorial(n - 1)


@lru_cache(maxsize=None)
def fibonacci(n: int) -> int:
    """Return the n-th Fibonacci number (0-indexed)."""
    if n < 0:
        raise ValueError("fibonacci is not defined for negative numbers")
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def recursive_sum(values: list[int]) -> int:
    """Return the sum of a list, by peeling off its first element."""
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])


def main() -> None:
    print("factorial(5) =", factorial(5))
    print("fibonacci(10) =", fibonacci(10))
    print("recursive_sum([1, 2, 3, 4]) =", recursive_sum([1, 2, 3, 4]))


if __name__ == "__main__":
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(5) == 120
    assert factorial(10) == 3628800
    try:
        factorial(-1)
    except ValueError:
        pass
    else:
        raise AssertionError("factorial(-1) should raise")

    assert [fibonacci(n) for n in range(8)] == [0, 1, 1, 2, 3, 5, 8, 13]
    assert fibonacci(20) == 6765

    assert recursive_sum([]) == 0
    assert recursive_sum([7]) == 7
    assert recursive_sum([1, 2, 3, 4]) == 10
    print("All tests passed.")
    main()
