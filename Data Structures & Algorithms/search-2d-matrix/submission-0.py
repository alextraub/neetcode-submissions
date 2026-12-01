class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])
        
        t, b = 0, m-1

        while t <= b:
            row = (t + b) // 2

            if target < matrix[row][0]:
                b = row - 1
            elif target > matrix[row][n-1]:
                t = row + 1
            else:
                l, r = 0, n-1

                while l <= r:
                    col = (l + r) // 2

                    if target == matrix[row][col]:
                        return True
                    
                    if target < matrix[row][col]:
                        r = col - 1
                    else:
                        l = col + 1
                break


        return False