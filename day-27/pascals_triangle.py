"""Day 27: Pascal's Triangle.

Given a number of rows, build Pascal's triangle: each row starts
and ends with 1, and every inner value is the sum of the two values
above it.
"""


def pascals_triangle(num_rows: int) -> list[list[int]]:
    triangle: list[list[int]] = []
    for row_index in range(num_rows):
        row = [1] * (row_index + 1)
        for col in range(1, row_index):
            row[col] = triangle[row_index - 1][col - 1] + triangle[row_index - 1][col]
        triangle.append(row)
    return triangle


if __name__ == "__main__":
    cases = [
        (0, []),
        (1, [[1]]),
        (2, [[1], [1, 1]]),
        (3, [[1], [1, 1], [1, 2, 1]]),
        (5, [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]),
        (6, [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1], [1, 5, 10, 10, 5, 1]]),
    ]
    for num_rows, expected in cases:
        assert pascals_triangle(num_rows) == expected, num_rows
    # Row sums double each time: row i sums to 2**i.
    for i, row in enumerate(pascals_triangle(8)):
        assert sum(row) == 2**i, row
    print(f"All {len(cases) + 2} tests passed.")
    for row in pascals_triangle(5):
        print(row)
