# 785. Is Graph Bipartite? (Medium)
# https://leetcode.com/problems/is-graph-bipartite/

class Solution:
    def isBipartite(self, graph: list[list[int]]) -> bool:
        #color every node red or black and return true if we can traverse it such that no two neighbors are the same color
        #loop through indices and do a bfs recoloring neighbors to other color and then doing bfs on the neighbors
        #we store a dictionary of that indices color where its index mapped to color we use that for checks of seen yet / what color a node is

        #graph = [[1,2,3],[0,2],[0,1,3],[0,2]]

        q = deque()
        seen = {}
        flag = True

        for i in range(len(graph)):
            if not flag:
                break

            if i not in seen:
                seen[i] = "black"
                q.append(i)

                while q and flag:
                    j = q.popleft()

                    for neighbor in graph[j]:
                        if neighbor not in seen:
                            if seen[j] == "black":
                                seen[neighbor] = "red"
                                q.append(neighbor)
                            else:
                                seen[neighbor] = "black"
                                q.append(neighbor)
                        else:
                            if seen[neighbor] == seen[j]:
                                flag = False
        return flag
