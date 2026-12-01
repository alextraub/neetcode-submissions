class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        ROWS, COLS = len(grid), len(grid[0])

        def bfs(r, c):
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or grid[r][c] == '0' or (r, c) in visited:
                return False
            visited.add((r, c))
            
            bfs(r-1, c)
            bfs(r+1, c)
            bfs(r, c-1)
            bfs(r, c+1)
            return True
            
        
        total = 0
        for r in range(ROWS):
            for c in range(COLS):
                if bfs(r,c):
                    total += 1
        
        return total
