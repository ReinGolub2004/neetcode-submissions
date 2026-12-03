# 200. Number of Islands (Medium)
# https://leetcode.com/problems/number-of-islands/

from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        #initialize directions, island count, queue, edges
        directions = [(0,1), (1,0), (-1,0), (0,-1)]
        rows = len(grid)
        cols = len(grid[0])
        islandCount = 0
        q = deque()


        #BFS Algo
        for r in range(rows):
            for c in range(cols):
            #search the whole grid searching until we find a one
            #once we find a one we add to the island count sink that and add it to the queue
                if grid[r][c] ==  "1":
                    islandCount += 1
                    q.append((r,c))
                    grid[r][c] = "0"
                    while q:
                        cr,cc = q.popleft()
                        for direction in directions:
                            nr = cr + direction[0]
                            nc = cc + direction[1]
                            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
                                q.append((nr,nc))
                                grid[nr][nc] = "0"
        return islandCount
        
      
        #while there is a queue

        #popleft and get the row and column
        #search that row and columns neighbors for ones
        #if it has a valid neighbor we add it to the queue and mark it as seen by sinking it

        #return the count of islands
