class Solution:
    DIRS = [[0, 1], [0, -1], [1, 0], [-1, 0]]
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        n = len(grid)
        m = len(grid[0])
        cnt = 0 
        maxCnt = 0
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    # cnt += self.dfs(grid, i, j, n, m)
                    # we could also only cnt the island 1 at a time
                    cnt = self.dfs(grid, i, j, n, m)
                    maxCnt = max(maxCnt, cnt)
                    # cnt = 0
                    # if we are counting 1 at a time we do not have to reset
        return maxCnt

    def dfs(self, grid, row, col, n, m) -> int:
        # boundry case
        if row < 0 or col < 0 or row >= n or col >= m or grid[row][col] != 1:
            return 0
        # mark as visited
        grid[row][col] = 0
        # mark cnt as 1
        cnt = 1
        # traverse
        for directions in self.DIRS:
            newRow = row + directions[0]
            newCol = col + directions[1]
            cnt += self.dfs(grid, newRow, newCol, n, m)
        return cnt