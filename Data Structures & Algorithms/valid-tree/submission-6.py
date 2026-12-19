class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        #in an undirected graph with no dupe edges if there are an equal or more amount of edges then there has to be a cycle somewhere 
        if len(edges) > n - 1:
            return False
        if len(edges) < n - 1:
            return False
        
        #build adj list
        adj = defaultdict(list)
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)


        #do a bfs
        q = deque()
        q.append((0,0))
        seen = set()
        seen.add(0)
        while q:
            node, parent = q.popleft()
            for neighbor in adj[node]:
                #cycle
                if neighbor in seen and neighbor != parent:
                    return False

                elif neighbor not in seen:
                    q.append((neighbor,node))
                    seen.add(neighbor)
        
        if len(seen) != n:
            return False

        return True
                
                

        

        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        #disjoint set -> cycle detection
        #if a parent is still itself we can return false 
        #find
        #example 2:
        #0 1 2 3 4 
        #0 1 2 3 4
        #if n == 1:
            #return True
        
        #def find(node):
            #while parent[node] != node:
                #node = parent[node]
            
            #return node

        #parent = {}
        #for a, b in edges:
            #parent[a] = a
            #parent[b] = b

        #for i in range(n):
            #if i not in parent:
                #return False
        
        #for a, b in edges:
            #parentA = find(a)
            #parentB = find(b)

            #if parentA == parentB:
                #return False
            
            #parent[parentB] = parentA

        #check = find(0)
        #for i in range(n):
            #if find(i) != check:
                #return False
        
        
        #return True
        
        #trace 





        