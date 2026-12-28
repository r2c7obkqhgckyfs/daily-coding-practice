# Day 24: Best Time to Buy and Sell Stock

Given daily prices, buy on one day and sell on a later day.
Return the maximum profit, or 0 if no profitable trade exists.

## Approach

Scan once, remembering the lowest price seen so far. At each day,
the best profit from selling today is `price - lowest`; keep the
maximum. This is O(n) time and O(1) extra space, and it naturally
enforces buy-before-sell because `lowest` only covers past days.

## Run

```bash
python3 day-24/best_time_to_buy_stock.py
```

The script runs a few `assert` self-tests, then prints example results.
