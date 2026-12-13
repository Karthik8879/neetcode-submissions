class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = {}
        for i in range(1, n+1):
            adj[i] = []
            
        for src, dest, weight in times:
            adj[src].append((dest, weight))
        return self.dijkstra(adj, n, k)
        
    def dijkstra(self, adj, n, start):
        minHeap = [(0, start)]
        visited = set()
        delay = 0

        while minHeap and len(visited) < n:
            distance, node = heapq.heappop(minHeap)

            if node in visited:
                continue

            visited.add(node)
            delay = distance

            for neighbor, weight in adj.get(node, []):
                if neighbor not in visited:
                    heapq.heappush(minHeap, (distance + weight, neighbor))

        return delay if len(visited) == n else -1