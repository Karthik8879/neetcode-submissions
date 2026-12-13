class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adjList = {}
        for i in range(n):
            adjList[i] = []
        
        for source, destination, weight in flights:
            adjList[source].append((destination, weight))
        
        return self.dijkstra(adjList, src, dst, k, n)
    
    def dijkstra(self, adjList, src, dst, k, n):
        maxFlights = k+1 # here we were given MAX STOP = K so we derive that max Flights that can be taken = k+1
        minHeap = [(0, src, 0)] # [cost, src, flightsUsed]
        visited = set() # storing the visited nodes
        # total_cost = 0 # what we are going to return

        # here we are going to traverse wrt elements present in minHeap
        # also max all visited case
        while minHeap:
            cost, node, flightsUsed = heapq.heappop(minHeap)

            # if we have already seen the node then we will skip it
            if (node, flightsUsed) in visited:
                continue
            
            visited.add((node, flightsUsed))

            if node == dst:
                return cost

            if flightsUsed == maxFlights:
                continue

            for neighbour, edgeCost in adjList[node]:
                nextFlights = flightsUsed + 1
                if (neighbour, nextFlights) in visited:
                    continue
                heapq.heappush(minHeap, (cost+edgeCost, neighbour, nextFlights))
        return -1