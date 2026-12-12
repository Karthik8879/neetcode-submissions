class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adjList = []
        for _ in range(n+1):
            adjList.append([])
        
        for src, dest, wt in times:
            adjList[src].append((dest, wt))
        
        inf = float("inf")
        shortest = [inf] * (n+1)

        minHeap = [[0, k]]

        while minHeap:
            w1, node1 = heapq.heappop(minHeap)

            if shortest[node1] != inf:
                continue # we have already found the shortest before before itself
            
            # mark the current in shortest
            shortest[node1] = w1

            # now do bfs basically
            for node2, w2 in adjList[node1]:
                if shortest[node2] != inf:
                    continue
                heapq.heappush(minHeap, [w1+w2, node2])
        
        for i in range(1, len(shortest)):
            if shortest[i] == inf:
                return -1
        return max(shortest[1:])