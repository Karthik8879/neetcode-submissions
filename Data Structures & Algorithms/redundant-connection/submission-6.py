class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)+1
        adjList = []
        for i in range(n):
            adjList.append([])
        
        for edge1, edge2 in edges:
            state = [0] * n
            if self.dfs(adjList, edge1, edge2, state):
                return [edge1, edge2]
            adjList[edge1].append(edge2)
            adjList[edge2].append(edge1)

        return []

    def dfs(self, adjList, node, target, state):
        if node == target:
            return True
        if state[node] == 1:
            return False
        if state[node] == 2:
            return True
        state[node] = 1
        for neighbour in adjList[node]:
            if state[neighbour] == 0:
                if self.dfs(adjList, neighbour, target, state):
                    return True
        state[node] = 2
        return False
