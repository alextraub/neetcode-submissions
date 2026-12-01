class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        dp = [[0] * (capacity + 1) for _ in range(len(weight))]

        for c in range(capacity + 1):
            if c >= weight[0]:
                dp[0][c] = profit[0]

        for r in range(1, len(profit)):
            for c in range(1, capacity + 1):
                skip = dp[r-1][c]
                include = 0
                if c - weight[r] >= 0:
                    include = profit[r] + dp[r-1][c - weight[r]]
                dp[r][c] = max(skip, include)
        return dp[-1][-1]


            

            