class Solution:
    def shortestPath(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        q = deque()
        visited = set()
        q.append([0,0])
        visited.add((0, 0))
        dirs = [[0, 1], [0, -1], [1, 0], [-1, 0]]

        res = 0
        while q:
            L = len(q)
            for _ in range(L):
                r, c = q.popleft()
                if r == ROWS - 1 and c == COLS - 1:
                    return res
                
                for dr, dc in dirs:
                    if dr + r < 0 or dc + c < 0 or dr + r >= ROWS or dc + c >= COLS:
                        continue
                    if (dr + r, dc + c) in visited or grid[r + dr][c + dc] == 1:
                        continue
                    visited.add((dr + r, dc + c))
                    q.append([dr + r, dc + c])
            res += 1
                    
                

        return -1