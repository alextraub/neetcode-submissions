class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        dp = {}

        def dfs(i, cap):
            if i >= len(profit):
                return 0
            if (i, cap) in dp:
                return dp[(i, cap)]
            newProfit = dfs(i + 1, cap)
            dp[(i, cap)] = newProfit
            newCap = cap - weight[i]
            if newCap >= 0:
                newProfit = max(profit[i] + dfs(i+1, newCap), newProfit)
                dp[(i, cap)] = newProfit
            return dp[(i, cap)]
            
        return dfs(0, capacity)
            