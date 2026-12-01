class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROWS, COLS = len(matrix), len(matrix[0])

        if matrix[0][0] > target or matrix[ROWS-1][COLS-1] < target:
            return False
        
        top, bottom = 0, ROWS - 1

        while top <= bottom:
            mRow = (top + bottom) // 2

            if matrix[mRow][0] > target:
                bottom = mRow - 1
                continue

            if matrix[mRow][COLS-1] < target:
                top = mRow + 1
                continue
            
            l, r = 0, COLS - 1
            row = matrix[mRow]
            while l <= r:
                mCol = (l + r) // 2

                if row[mCol] == target:
                    return True
                
                if row[mCol] < target:
                    l = mCol + 1
                else:
                    r = mCol - 1

            break
        

        return False