class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)
        return self.dijkstra(grid, n, (0, 0))
        
    def dijkstra(self, grid, n, start):
        startRow, startCol = start
        minHeap = [(grid[startRow][startCol], startRow, startCol)]
        visited = set()
        DIRS = ((0, 1), (0, -1), (1, 0), (-1, 0))

        while minHeap:
            time, row, col = heapq.heappop(minHeap)

            if (row, col) in visited:
                continue

            visited.add((row, col))
            
            if (row, col) == (n - 1, n - 1):
                return time

            for directions in DIRS:
                newRow = row + directions[0]
                newCol = col + directions[1] 
                if newRow < 0 or newCol < 0 or newRow >= n or newCol >= n:
                    continue
                if (newRow, newCol) in visited:
                    continue
                nextTime = max(time, grid[newRow][newCol])
                heapq.heappush(minHeap, (nextTime, newRow, newCol))

        return -1