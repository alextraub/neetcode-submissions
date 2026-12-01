class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()

        def dfs(r, c):
            if r < 0 or c < 0 or r >= ROWS or c >= COLS:
                return 0
            if (r, c) in visited or grid[r][c] == 1:
                return 0
            if r == ROWS -1 and c == COLS - 1:
                return 1
            
            visited.add((r, c))
            dirs = [[0, 1], [0, -1], [1, 0], [-1, 0]]
            total = 0
            for dr, dc in dirs:
                total += dfs(r+dr, c+dc)

            visited.remove((r, c))
            return total
        
        return dfs(0, 0)