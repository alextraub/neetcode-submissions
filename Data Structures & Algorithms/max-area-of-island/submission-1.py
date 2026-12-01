class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        seen = set()
        def bfs(r, c):
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or (r, c) in seen or grid[r][c] == 0:
                return 0
            seen.add((r,c))
            return 1 + bfs(r+1, c) + bfs(r-1, c) + bfs(r, c+1) + bfs(r, c-1)
        
        maxA = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    maxA = max(maxA, bfs(r, c))
        
        return maxA