class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        #disjoint set -> cycle detection
        #if a parent is still itself we can return false 
        #find
        #example 2:
        #0 1 2 3 4 
        #0 1 2 3 4
        if n == 1:
            return True
        
        def find(node):
            while parent[node] != node:
                node = parent[node]
            
            return node
        parent = {}
        for a, b in edges:
            parent[a] = a
            parent[b] = b

        for i in range(n):
            if i not in parent:
                return False
        
        for a, b in edges:
            parentA = find(a)
            parentB = find(b)

            if parentA == parentB:
                return False
            
            parent[parentB] = parentA
            
        check = find(0)
        for i in range(n-1):
            if find(i) != check:
                return False
        
        
        return True
        
        #trace 





        