class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        seen = set()
        maxArea = 0

        def dfs(r, c) -> int:
            if min(r, c) < 0 or r >= ROWS or c >= COLS or (r, c) in seen or grid[r][c] == 0:
                return 0
            
            seen.add((r, c))

            return 1 + dfs(r+1, c) + dfs(r-1, c) + dfs(r, c+1) + dfs(r, c-1)

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1 and (r, c) not in seen:
                    maxArea = max(maxArea, dfs(r, c))

        return maxArea