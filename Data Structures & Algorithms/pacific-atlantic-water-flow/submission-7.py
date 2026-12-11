from collections import deque
class Custom:
    def __init__(self, isPacific=False, isAtlantic=False):
        self.isPacific = isPacific
        self.isAtlantic = isAtlantic

class Solution:
    DIRS = [[0,1], [0,-1], [1,0], [-1,0]]
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        n = len(heights)
        m = len(heights[0])

        # cells = [[Custom() for _ in range(m)] for _ in range(n)]
        cells = []
        for i in range(n):
            row = []
            for j in range(m):
                row.append(Custom())
            cells.append(row)

        pacificQueue = deque()
        atlanticQueue = deque()

        for i in range(n):
            for j in range(m):
                if i == 0 or j == 0:
                    cells[i][j].isPacific = True
                    pacificQueue.append((i, j))
                if i == n-1 or j == m-1:
                    cells[i][j].isAtlantic = True
                    atlanticQueue.append((i, j))

        self.bfs(heights, pacificQueue, cells, n, m, "pacific")
        self.bfs(heights, atlanticQueue, cells, n, m, "atlantic")

        res = []
        for i in range(n):
            for j in range(m):
                if cells[i][j].isPacific and cells[i][j].isAtlantic:
                    res.append([i,j])
        return res


    def bfs(self, grid, queue, cells, n, m, oceanType):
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
                    if newRow < 0 or newCol < 0 or newRow >= n or newCol >= m or grid[newRow][newCol] < grid[row][col]:
                        continue
                    if oceanType == "pacific":
                        if cells[newRow][newCol].isPacific == True:
                            continue
                        else:
                            cells[newRow][newCol].isPacific = True
                    if oceanType == "atlantic":
                        if cells[newRow][newCol].isAtlantic == True:
                            continue
                        else:
                            cells[newRow][newCol].isAtlantic = True
                    queue.append((newRow, newCol))
