# 1091. Shortest Path in Binary Matrix (Medium)
# https://leetcode.com/problems/shortest-path-in-binary-matrix/

class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        #0 1 2
      #0 2 2 2
      #1 1 1 2
      #2 1 1 0

      #start at 0,0 check all 8 directions
      #first bfs "ripple" to reach n-1, n-1 is the shortest path
      #(0,0) mark as visited make it -1 -> (0,1) 
      #when we add something to the queue we mark it as visited
      #(0,2)  cant go anywhere dont add anything to queue
      #(1,2)  -> (2,2) reached n-1 n-1 we return that length


      #declarations
        rows = len(grid)
        directions = [(1,1),(-1,-1),(-1,1),(1,-1),(0,1),(1,0),(-1,0),(0,-1)]
        q = deque()
        distance = 1

      #edge cases
        if grid[0][0] == 1 or grid[rows - 1][rows - 1] == 1:
            return -1

        if rows - 1 == 0:
            return 1
        
        #initializing the start of the bfs
        q.append((0,0))
        grid[0][0] = -1

        while q:
            for _ in range(len(q)):
                r, c = q.popleft()

                for ar, ac in directions:
                    nr = r + ar
                    nc = c + ac
                    if 0 <= nr < rows and 0 <= nc < rows and grid[nr][nc] == 0:
                    
                        #if we have reached the destination
                        if nr == rows - 1 and nc == rows - 1:
                            return distance + 1

                        grid[nr][nc] = -1
                        q.append((nr,nc))

            distance += 1

                    
        
        return -1 

## 0 1 2
#0 v v 0
#1 v 1 0
#2 0 0 0

#distance = 2
#q = (0,1) (1,0)
#mustCheck = 2
