from collections import deque
class Solution:
    DIRS = [[0,1], [0,-1], [1,0], [-1,0]]
    def orangesRotting(self, grid: List[List[int]]) -> int:
        n = len(grid)
        m = len(grid[0])
        queue = deque()
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 2:
                    queue.append((i,j))
        ans = self.bfs(grid, queue, n, m)
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    return -1
        return ans

    def bfs(self, grid, queue, n, m):
            cnt = 0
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
                        if newRow < 0 or newCol < 0 or newRow >= n or newCol >= m or grid[newRow][newCol] != 1:
                            continue
                        # mark as visite
                        grid[newRow][newCol] = 2
                        #append into queue
                        queue.append((newRow, newCol))
                if queue: 
                    cnt += 1
            return cnt