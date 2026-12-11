class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adjList = []
        for _ in range(numCourses):
            adjList.append([])

        for course, prerequisite in prerequisites:
            adjList[prerequisite].append(course)
        
        state = [0] * numCourses

        for i in range(numCourses):
            if state[i] == 0:
                if not self.dfs(adjList, i, state):
                    return False
        return True
    
    def dfs(self, graph, node, state):
        # base case
        if state[node] == 1:
            return False # already visited
        if state[node] == 2:
            return True # already processed
        # mark as visited
        state[node] = 1
        for neighbour in graph[node]:
            if not self.dfs(graph, neighbour, state):
                return False
        #mark as visited
        state[node] = 2
        return True