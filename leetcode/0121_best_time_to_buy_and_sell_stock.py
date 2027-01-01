# Best Time to Buy and Sell Stock (Easy)
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
# Idea: remember the lowest price so far, and check the profit if I sell today
# Time: O(n)   one loop
# Space: O(1)  only simple variables
# Redo on: 2027-01-08


class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        minPrice = float("inf")
        profit = 0

        for price in prices:
            minPrice = min(minPrice, price)
            profit = max(profit, price - minPrice)

        return profit


if __name__ == "__main__":
    tests = [
        ("example 1", [7, 1, 5, 3, 6, 4], 5),
        ("example 2, going down", [7, 6, 4, 3, 1], 0),
        ("going up", [1, 2, 3, 4, 5], 4),
        ("one day", [5], 0),
        ("same price", [3, 3, 3], 0),
        ("lowest price on the last day", [2, 4, 1], 2),
        ("best profit before the lowest price", [3, 8, 1, 4], 5),
        ("very long list", list(range(100_000)), 99_999),
    ]

    sol = Solution()
    for name, prices, expected in tests:
        result = sol.maxProfit(prices)
        print("OK " if result == expected else "BAD", name, "->", result, f"(expected {expected})")
