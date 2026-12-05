class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        q = deque()
        fresh_left = 0

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    q.append((r, c))
                elif grid[r][c] == 1:
                    fresh_left += 1
        
        if fresh_left == 0:
            return 0
        
        time = -1
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()

                dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]

                for dr, dc in dirs:
                    R, C = r + dr, c + dc

                    if min(R, C) < 0 or R >= ROWS or C >= COLS or grid[R][C] != 1:
                        continue
                    
                    grid[R][C] = 2
                    fresh_left -= 1
                    q.append((R, C))
            time += 1


        return -1 if fresh_left != 0 else time