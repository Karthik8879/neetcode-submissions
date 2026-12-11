from collections import deque
class Solution:
    DIRS = [[0,1], [0,-1], [1,0], [-1,0]]
    INF = 2147483647
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        queue = deque()
        n = len(grid)
        m = len(grid[0])
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 0:
                    queue.append((i, j))
        self.dfs(grid, queue, n, m)
        
    def dfs(self, grid, queue, n, m):
          while queue:
            size = len(queue)
            for i in range(size):
                cell = queue.popleft()
                row = cell[0]
                col = cell[1]
                for directions in self.DIRS:
                    newRow = row + directions[0]
                    newCol = col + directions[1]
                    if newRow < 0 or newCol < 0 or newRow >= n or newCol >= m or grid[newRow][newCol] != self.INF:
                        continue
                    #mark as visited
                    grid[newRow][newCol] = 1 + grid[row][col]
                    queue.append((newRow, newCol))
        