# 994. Rotting Oranges (Medium)
# https://leetcode.com/problems/rotting-oranges/

from collections import deque
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        #initialize directions
        directions = [(1,0), (0,1), (-1,0), (0,-1)]
        rows = len(grid)
        cols = len(grid[0])
        q = deque()
        freshCnt = 0

        minutes = 0

        #find all the initial rotting oranges and add them to queue
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    q.append((r,c))
                elif grid[r][c] == 1:
                    freshCnt += 1
        
        #if there isnt any rotting oranges we can return -1 / keep in mind case of every orange already rotten
        if freshCnt == 0:
            return 0
        if len(q) == 0:
            return -1
        


        

        while q and freshCnt > 0:
            for _ in range(len(q)):
            #BFS ALG
                cr, cc = q.popleft()
                #pop element in queue

                #find neighbors that are fresh oranges
                for direction in directions:
                    nr = cr + direction[0]
                    nc = cc + direction[1]
                    if 0 <=  nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        #add them to queue
                        grid[nr][nc] = 2
                        freshCnt -= 1
                        q.append((nr,nc))
            minutes += 1
            

        if freshCnt != 0:
            return -1

        return minutes
