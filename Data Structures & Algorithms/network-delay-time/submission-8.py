class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = {}
        for i in range(1, n+1):
            adj[i] = []
            
        for src, dest, weight in times:
            adj[src].append((dest, weight))
        
        minHeap = [(0, k)]
        shortest = {}

        while minHeap and len(shortest) < n:
            distance, node = heapq.heappop(minHeap)
            if node in shortest:
                continue
            shortest[node] = distance
            for neighbour, weight in adj[node]:
                if neighbour not in shortest:
                    heapq.heappush(minHeap, (distance+weight, neighbour))
        if len(shortest) != n:
            return -1
        return max(shortest.values())