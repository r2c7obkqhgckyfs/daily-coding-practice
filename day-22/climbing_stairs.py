"""Day 22: Climbing Stairs.

You climb a staircase with n steps, taking 1 or 2 steps at a time.
Count how many distinct ways there are to reach the top.
"""


def climb_stairs(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    a, b = 1, 1  # ways for 0 and 1 steps
    for _ in range(n):
        a, b = b, a + b
    return a


if __name__ == "__main__":
    cases = [(0, 1), (1, 1), (2, 2), (3, 3), (4, 5), (5, 8), (10, 89), (20, 10946)]
    for n, expected in cases:
        assert climb_stairs(n) == expected, n
    print(f"All {len(cases)} tests passed.")
    for n, _ in cases[:6]:
        print(f"{n} steps: {climb_stairs(n)} ways")
