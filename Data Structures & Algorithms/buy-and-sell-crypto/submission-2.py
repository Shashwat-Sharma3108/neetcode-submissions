class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mini = float("inf")
        maxp = 0

        for price in prices:
            maxp = max(maxp, price-mini)
            mini = min(price, mini)
        return maxp