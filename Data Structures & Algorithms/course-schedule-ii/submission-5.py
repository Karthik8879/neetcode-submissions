class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adjList = []
        for i in range(numCourses):
            adjList.append([])
        for course, preprequisite in prerequisites:
            adjList[preprequisite].append(course)
        state = [0] * numCourses
        res = []
        for i in range(numCourses):
            if state[i] == 0:
                if not self.dfs(adjList, i, state, res):
                    return []
        return list(reversed(res))
    
    def dfs(self, adjList, node, state, res) -> bool:
        # base case
        if state[node] == 1:
            return False
        if state[node] == 2:
            return True
        # mark as visited
        state[node] = 1
        for neighbour in adjList[node]:
            if not self.dfs(adjList, neighbour, state, res):
                return False
        state[node] = 2
        res.append(node)
        return True