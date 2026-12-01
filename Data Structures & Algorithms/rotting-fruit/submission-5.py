class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()
        num_fruits = 0
        q = deque()

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    continue
                num_fruits += 1
                if grid[r][c] == 2:
                    visited.add((r,c))
                    q.append((r,c))
        
        if num_fruits == 0:
            return 0
        
        def addCell(r, c):
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or (r, c) in visited or grid[r][c] != 1:
                return
            visited.add((r,c))
            q.append((r,c))

        time = -1
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()
                addCell(r+1, c)
                addCell(r-1, c)
                addCell(r, c+1)
                addCell(r, c-1)
            time += 1





        return time if len(visited) == num_fruits else -1