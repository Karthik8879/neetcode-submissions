class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adjList = []
        for _ in range(n+1):
            adjList.append([])
        
        for src, dest, wt in times:
            adjList[src].append((dest, wt))
        
        shortest = {}
        minHeap = [[0, k]]

        while minHeap:
            w1, node1 = heapq.heappop(minHeap)
            if node1 in shortest:
                continue # we already have shortest path
            
            # if we have not already saved it then save it
            shortest[node1] = w1

            # now we are doing bfs over here
            for node2, w2 in adjList[node1]:
                if node2 in shortest:
                    continue
                heapq.heappush(minHeap, [w1+w2, node2])
        
        if len(shortest) != n:
            return -1
        return max(shortest.values())