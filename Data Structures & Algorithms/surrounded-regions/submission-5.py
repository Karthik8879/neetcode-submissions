from collections import deque
class Solution:
    DIRS = [[0,1], [0,-1], [1,0], [-1,0]]
    def solve(self, board: List[List[str]]) -> None:
        queue = deque()
        n = len(board)
        m = len(board[0])
        for i in range(n):
            for j in range(m):
                if i == 0 or j == 0 or i == n-1 or j == m-1:
                    if board[i][j] == "O":
                        board[i][j] = "#"
                        queue.append((i, j))
        self.bfs(board, queue, n, m)
        for i in range(n):
            for j in range(m):
                if board[i][j] == "#":
                    board[i][j] = "O"
                elif board[i][j] == "O":
                    board[i][j] = "X"
    
    def bfs(self, board, queue, n, m):
        while queue:
            size = len(queue)
            for i in range(size):
                cell = queue.popleft()
                row = cell[0]
                col = cell[1]
                for directions in self.DIRS:
                    newRow = row + directions[0]
                    newCol = col + directions[1]
                    # base case
                    if newRow < 0 or newCol < 0 or newRow >= n or newCol >= m or board[newRow][newCol] != "O":
                        continue
                    # mark as visited
                    board[newRow][newCol] = "#"
                    # append into queue
                    queue.append((newRow, newCol))