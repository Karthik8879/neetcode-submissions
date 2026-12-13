class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        N = len(points)

        adjList = {i : [] for i in range(N)}

        for i in range(N):
            x1, y1 = points[i]
            for j in range(i+1, N):
                x2, y2 = points[j]
                dist = abs(x1-x2) + abs(y1-y2)
                adjList[i].append((j, dist))
                adjList[j].append((i, dist))
        return self.prim(adjList, N, 0)

    def prim(self, adj, n, start):
        heap = [(0, start)]
        visited = set()
        total = 0

        while heap and len(visited) < n:
            edge_cost, node = heapq.heappop(heap)
            if node in visited:
                continue

            visited.add(node)
            total += edge_cost

            for neighbor, weight in adj.get(node, []):
                if neighbor not in visited:
                    heapq.heappush(heap, (weight, neighbor))

        return total