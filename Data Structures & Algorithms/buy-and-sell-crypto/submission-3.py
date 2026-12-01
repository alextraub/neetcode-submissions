class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxP = 0
        minBuy = prices[0]

        for amt in prices:
            maxP = max(maxP, amt - minBuy)
            minBuy = min(minBuy, amt)

        return maxP 