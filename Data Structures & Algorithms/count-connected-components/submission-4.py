class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adjList = []
        for i in range(n):
            adjList.append([])
        for edge1, edge2 in edges:
            adjList[edge1].append(edge2)
            adjList[edge2].append(edge1)
            
        state = [0] * n

        cnt = 0

        for i in range(n):
            if state[i] == 0:
                self.dfs(adjList, i, state, -1)
                cnt += 1
        return cnt

    def dfs(self, adjList, node, state, parent):
        if state[node] == 1:
            return 0
        if state[node] == 2:
            return 1
        # mark as visited
        state[node] = 1
        for neighbour in adjList[node]:
            if neighbour == parent:
                continue
            self.dfs(adjList, neighbour, state, node)
        state[node] = 2
    