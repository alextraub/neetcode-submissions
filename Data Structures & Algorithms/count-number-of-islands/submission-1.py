class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        seen = set()

        def dfs(r, c):
            if r < 0 or c < 0 or r >= len(grid) or c >= len(grid[0]) or (r,c) in seen:
                return False
            
            seen.add((r,c))
            
            if grid[r][c] == "0":
                return False
            
            dfs(r+1, c)
            dfs(r-1, c)
            dfs(r, c+1)
            dfs(r, c-1)

            return True

        count = 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == '0':
                    continue
                if dfs(r,c):
                    count += 1

        return count