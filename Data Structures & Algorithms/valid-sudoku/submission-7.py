class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(len(board)):
            if not (self.helperRow(board, i) and self.helperCol(board, i)):
                return False
        for i in range(0, 9, 3):
            for j in range(0, 9, 3):
                if not self.helperGrid(board, i, j):
                    return False
        return True
    def helperRow(self, board: List[List[str]], row: int) -> bool:
        hs = set()
        for i in range(len(board)):
            if board[row][i] == '.':
                continue
            if board[row][i] in hs:
                return False
            hs.add(board[row][i])
        return True
    def helperCol(self, board: List[List[str]], col: int) -> bool:
        hs = set()
        for i in range(len(board)):
            if board[i][col] == '.':
                continue
            if board[i][col] in hs:
                return False
            hs.add(board[i][col])
        return True

    def helperGrid(self, board: List[List[str]], row: int, col: int) -> bool:
        hs = set()
        for i in range(row, row+3):
            for j in range(col, col+3):
                if board[i][j] == '.':
                    continue
                if board[i][j] in hs:
                    return False
                hs.add(board[i][j])
        return True