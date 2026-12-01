class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_buy = prices[0]
        max_p = 0

        for price in prices[1:]:
            min_buy = min(min_buy, price)
            max_p = max(max_p, price - min_buy)

        return max_p