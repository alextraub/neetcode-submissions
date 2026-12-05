WATER = -1
CHEST = 0
LAND = 2147483647

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS = len(grid), len(grid[0])

        visited = set()
        q = deque()

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == CHEST:
                    q.append((r,c))
        
        length = 0
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()

                if min(r, c) < 0 or r >= ROWS or c >= COLS or (r, c) in visited or grid[r][c] == WATER:
                    continue
                
                visited.add((r,c))
                grid[r][c] = length
                dirs = [(0,1),(0,-1),(1,0),(-1,0)]
                for dr, dc in dirs:
                    q.append((r + dr, c + dc))

            length += 1