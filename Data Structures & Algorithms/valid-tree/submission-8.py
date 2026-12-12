class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adjList = []
        for i in range(n):
            adjList.append([])
        for edge1, edge2 in edges:
            adjList[edge1].append(edge2)
            adjList[edge2].append(edge1)
            
        state = [0] * n
        
        if not self.dfs(adjList, 0, state, -1):
            return False
        # return True
        # here we cannot directly put True because it can be case that we did not traverse all of the nodes
        for i in range(n):
            if state[i] != 2:
                return False
        return True

    def dfs(self, adjList, node, state, parent) -> bool:
        # base case
        if state[node] == 1:
            return False
        if state[node] == 2:
            return True
        # mark as visited
        state[node] = 1
        for neighbour in adjList[node]:
            if neighbour == parent:
                continue
            if not self.dfs(adjList, neighbour, state, node):
                return False
        state[node] = 2
        return True