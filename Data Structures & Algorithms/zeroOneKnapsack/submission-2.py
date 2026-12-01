class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        def dfs(i, cap):
            if i >= len(profit):
                return 0
            newProfit = dfs(i + 1, cap)
            newCap = cap - weight[i]
            if newCap >= 0:
                newProfit = max(profit[i] + dfs(i+1, newCap), newProfit)
            return newProfit
            
        return dfs(0, capacity)
            