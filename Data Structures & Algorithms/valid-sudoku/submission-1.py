class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for i in range(9)]
        cols = [set() for i in range(9)]
        squares = [set() for i in range(9)]

        def get_square_index(r, c):
            return c // 3 + 3 * (r // 3)
        
        for r in range(9):
            for c in range(9):
                if board[r][c] == '.':
                    continue

                square = get_square_index(r, c)
                if board[r][c] in rows[r] or board[r][c] in cols[c] or board[r][c] in squares[square]:
                    return False
                else:
                    rows[r].add(board[r][c])
                    cols[c].add(board[r][c])
                    squares[square].add(board[r][c])
        return True