class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        m, n = len(grid), len(grid[0])

        q = deque()
        visited = set()
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 0:
                    q.append((r,c))
                    visited.add((r,c))


        distance = 0
        def add(r, c):
            if min(r, c) < 0 or r == m or c == n or (r, c) in visited or grid[r][c] == -1:
                return
            q.append((r,c))
            visited.add((r,c))

        while q:
            for _ in range(len(q)):
                r, c = q.popleft()
                grid[r][c] = distance
                add(r+1, c)
                add(r-1, c)
                add(r, c+1)
                add(r, c-1)
            distance += 1
