class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROWS, COLS = len(matrix), len(matrix[0])

        if matrix[0][0] > target or matrix[ROWS-1][COLS-1] < target:
            return False
        
        top, bottom = 0, ROWS - 1

        while top <= bottom:
            if matrix[top][0] == target or matrix[bottom][0] == target or matrix[top][COLS-1] == target or matrix[bottom][COLS-1] == target:
                return True
            
            row = -1
            if matrix[top][0] < target and matrix[top][COLS - 1] > target:
                row = top
            elif matrix[bottom][0] < target and matrix[bottom][COLS - 1] > target:
                row = bottom
            else:
                row = (top + bottom) // 2

                if matrix[row][0] > target:
                    bottom = row - 1
                    continue

                if matrix[row][COLS-1] < target:
                    top = row + 1
                    continue
            
            l, r = 0, COLS - 1
            while l <= r:
                col = (l + r) // 2

                if matrix[row][col] == target:
                    return True
                
                if matrix[row][col] < target:
                    l = col + 1
                else:
                    r = col - 1

            break
        

        return False