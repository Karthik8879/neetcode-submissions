class Solution:
    DIRS = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    def numIslands(self, grid: List[List[str]]) -> int:
        n = len(grid)
        m = len(grid[0])
        cnt = 0
        for i in range(n):
            for j in range(m):
                if grid[i][j] == "1":
                    cnt += 1
                    self.dfs(grid, i, j, n, m)
        return cnt

    def dfs(self, grid, row, col, n, m) -> void:
        # base case --> boundry case
        if row < 0 or col < 0 or row >= n or col >= m or grid[row][col] != "1":
            return
        # mark as visited
        grid[row][col] = "0"
        for direction in self.DIRS:
            newRow = row + direction[0]
            newCol = col + direction[1]
            self.dfs(grid, newRow, newCol, n, m)
        