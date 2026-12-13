class Solution:

    class DisjointSet:
        def __init__(self, n):
            self.parent = list(range(n))
            self.size = [1] * n

        def find_ultimate_parent(self, node) -> int:
            if self.parent[node] != node:
                self.parent[node] = self.find_ultimate_parent(self.parent[node])
            return self.parent[node]

        def union_by_size(self, u, v) -> bool:
            ultimate_parent_u = self.find_ultimate_parent(u)
            ultimate_parent_v = self.find_ultimate_parent(v)

            if ultimate_parent_u == ultimate_parent_v:
                return False  # They were already connected.

            if self.size[ultimate_parent_u] < self.size[ultimate_parent_v]:
                self.parent[ultimate_parent_u] = ultimate_parent_v
                self.size[ultimate_parent_v] += self.size[ultimate_parent_u]
            elif self.size[ultimate_parent_v] <= self.size[ultimate_parent_u]:
                self.parent[ultimate_parent_v] = ultimate_parent_u
                self.size[ultimate_parent_u] += self.size[ultimate_parent_v]

            return True  # Two groups were joined.

    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        disjointSet = self.DisjointSet(n)
        component_count = n

        for u,v in edges:
            if disjointSet.union_by_size(u,v):
                component_count -= 1
        return component_count