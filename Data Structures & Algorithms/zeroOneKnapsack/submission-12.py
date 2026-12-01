class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        M, N = len(profit), capacity
        dp = [0] * (N+1)

        for c in range(N+1):
            if c >= weight[0]:
                dp[c] = profit[0]
        
        for i in range(1, M):
            curRow = [0] * (N+1)
            for c in range(1, N+1):
                skip = dp[c]
                include = 0
                if c - weight[i] >= 0:
                    include = profit[i] + dp[c - weight[i]]
                curRow[c] = max(skip, include)
            dp = curRow
        return dp[-1]