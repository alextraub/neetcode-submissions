class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        cols = [set() for _ in range(9)]
        squares = [set() for _ in range(9)]

        for r in range(9):
            row = set()
            for c in range(9):
                if board[r][c] == ".":
                    continue
                
                if board[r][c] in row:
                    return False
                if board[r][c] in cols[c]:
                    return False
                if board[r][c] in squares[c // 3 + 3 * (r // 3)]:
                    return False
                
                row.add(board[r][c])
                cols[c].add(board[r][c])
                squares[c // 3 + 3 * (r // 3)].add(board[r][c])
        

        return True