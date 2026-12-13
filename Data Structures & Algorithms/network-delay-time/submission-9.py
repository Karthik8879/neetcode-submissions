class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = {}
        for i in range(1, n+1):
            adj[i] = []
            
        for src, dest, weight in times:
            adj[src].append((dest, weight))
        
        minHeap = [(0, k)]
        visited = set()
        delay = 0

        while minHeap and len(visited) < n:
            distance, node = heapq.heappop(minHeap)
            if node in visited:
                continue
            visited.add(node)
            delay = distance
            for neighbour, weight in adj[node]:
                if neighbour not in visited:
                    heapq.heappush(minHeap, (distance+weight, neighbour))
        if len(visited) != n:
            return -1
        return delay