class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        M, N = len(grid), len(grid[0])
        INF = 2147483647
        q = deque()
        visited = set()

        def addCell(r, c):
            if min(r, c) < 0 or (r, c) in visited or r == M or c == N or grid[r][c] == -1:
                return
            visited.add((r,c))
            q.append((r,c))


        for r in range(M):
            for c in range(N):
                if grid[r][c] == 0:
                    visited.add((r,c))
                    q.append([r,c])
        
        dist = 0
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()
                grid[r][c] = dist
                addCell(r+1, c)
                addCell(r-1, c)
                addCell(r, c+1)
                addCell(r, c-1)
            dist += 1
