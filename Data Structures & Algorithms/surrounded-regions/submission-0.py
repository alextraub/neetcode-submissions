class Solution:
    def solve(self, board: List[List[str]]) -> None:
        m,n = len(board), len(board[0])
        visited = set()

        def dfs(r, c):
            if min(r, c) < 0 or r >= m or c >= n or (r, c) in visited or board[r][c] == 'X':
                return
            
            visited.add((r,c))
            dfs(r+1, c)
            dfs(r-1, c)
            dfs(r, c+1)
            dfs(r, c-1)
        
        # Visit every O square on a region touching the board edge
        for c in range(n):
            dfs(0, c)
            dfs(m-1, c)
        for r in range(1, m-1):
            dfs(r, 0)
            dfs(r, n-1)
        
        # All non-visited O squares must be part of a surrounded region so capture them
        for r in range(m):
            for c in range(n):
                if (r,c) in visited:
                    continue
                board[r][c] = 'X'