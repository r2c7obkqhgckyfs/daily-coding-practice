"""Day 24: Best Time to Buy and Sell Stock.

Given daily prices, buy on one day and sell on a later day.
Return the maximum profit, or 0 if no profitable trade exists.
"""


def max_profit(prices: list[int]) -> int:
    lowest = None
    best = 0
    for price in prices:
        if lowest is None or price < lowest:
            lowest = price
        elif price - lowest > best:
            best = price - lowest
    return best


if __name__ == "__main__":
    cases = [
        ([7, 1, 5, 3, 6, 4], 5),
        ([7, 6, 4, 3, 1], 0),
        ([], 0),
        ([5], 0),
        ([1, 2], 1),
        ([2, 1], 0),
        ([3, 3, 3], 0),
        ([2, 4, 1, 7], 6),
    ]
    for prices, expected in cases:
        assert max_profit(prices) == expected, prices
    print(f"All {len(cases)} tests passed.")
    for prices, _ in cases[:3]:
        print(f"{prices} -> max profit {max_profit(prices)}")
