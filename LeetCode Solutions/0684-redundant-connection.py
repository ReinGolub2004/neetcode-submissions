# 684. Redundant Connection (Medium)
# https://leetcode.com/problems/redundant-connection/

class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
    #disjoint set
    #1. everyone is their own root so we find all the edges and point them to themselves
    #init make a set of edges

        def find(node):
            while parent[node] != node:
                node = parent[node]

            return node

        parent = {}
        for a, b in edges:
            if a not in parent:
                parent[a] = a
            if b not in parent:
                parent[b] = b

        for a, b in edges:
            parent1 = find(a)
            parent2 = find(b)

            #if they arent in the same team
            if parent1 != parent2:
                parent[parent2] = parent1

            else:
                return [a,b]

    #first edge that has several from the cycle
        #kahns algorithm with count dict
        #adj = defaultdict(list)
        #degree = defaultdict(int)
        #q = deque()
        #for a, b in edges:
            #adj[a].append(b)
            #adj[b].append(a)
            #degree[a] += 1
            #degree[b] += 1

        #for node in degree:
            #if degree[node] == 1:
                #q.append(node)

        #while q:
            #node = q.popleft()
            #for neighbor in adj[node]:
                #degree[neighbor] -= 1
                #if degree[neighbor] == 1:
                    #q.append(neighbor)

        #for i in range(len(edges) -1, -1, -1):
            #n1 = edges[i][0]
            #n2 = edges[i][1]
            #if degree[n1] > 1 and degree[n2] > 1:
                #return [n1,n2]

    #Kahns algorithm#
    #strip leaves based on degree of edges only thing remaining is the cycle
        #q = deque()
        #adj = defaultdict(set)
        #ounts = defaultdict(int)
        #for n1, n2 in edges:
            #adj[n1].add(n2)
            #adj[n2].add(n1)

        #for key, value in adj.items():
            #if len(value) == 1:
                #q.append(key)

        #while q:
            #leaf = q.popleft()
            #neighbor = adj[leaf].pop()
            #adj[neighbor].remove(leaf)
            #del adj[leaf]
            #if len(adj[neighbor]) == 1:
                #q.append(neighbor)

        #for i in range(len(edges) - 1, -1, -1):
            #n1 = edges[i][0]
            #n2 = edges[i][1]
            #if n1 in adj and n2 in adj:
                #return [n1,n2]

    #adj
    #1: 2 5
    #2: 1 5
    #3: 2 4
    #4: 3
    #5: 1 2

    #adj list with bfs to check if we can still traverse ##
        #def bfs(adj):
            #seen = set()
            #q = deque()
            #q.append(1)
            #seen.add(1)
            #while q:
                ##node = q.popleft()

                #for edge in adj[node]:
                    #if edge not in seen:
                        #q.append(edge)
                        #seen.add(edge)

            #if len(seen) == len(adj):
                #return True
            #return False

        #n = len(edges)
        #adj = defaultdict(set)
        #for n1, n2 in edges:
            #adj[n1].add(n2)
            #adj[n2].add(n1)

        #for i in range(n-1, -1, -1):
            #n1 = edges[i][0]
            #n2 = edges[i][1]
            #adj[n1].remove(n2)
            #adj[n2].remove(n1)

            #if len(adj[n1]) == 0 or len(adj[n2]) == 0:
                #adj[n1].add(n2)
                #adj[n2].add(n1)
            #else:
                #if bfs(adj):
                    #return([n1,n2])

                #adj[n1].add(n2)
                #adj[n2].add(n1)
