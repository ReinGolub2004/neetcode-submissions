# 323. Number of Connected Components in an Undirected Graph (Medium)
# https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        #we could use a disjoint set and count how many nodes point to themselves
        #[0,1] [1,2] [3,4]

        #0 1 2 3 4
        #0 1 2 3 4
        def findRoot(node):
            while parent[node] != node:
                node = parent[node]
            return node

        parent = {}
        for i in range(n):
            parent[i] = i

        for a, b in edges:
            parentA = findRoot(a)
            parentB = findRoot(b)
            if parentA != parentB:
                parent[parentB] = parentA

        count = 0
        for key, value in parent.items():
            if key == value:
                count += 1

        return count

        #trace [0,1] [1,2] [3,4]

        #0 1 2 3 4
        #0 0 0 3 3 -> returns 2
