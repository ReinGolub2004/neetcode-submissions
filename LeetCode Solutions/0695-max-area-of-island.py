# 695. Max Area of Island (Medium)
# https://leetcode.com/problems/max-area-of-island/

from collections import deque
class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        directions = [(0,1), (1,0), (-1,0), (0,-1)]
        rows = len(grid)
        cols = len(grid[0])
        maxArea = 0
        curr = 0
        q = deque()
        
        
        
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1:
                    q.append((r,c))
                    grid[r][c] = 0
                    while q:
                        cr, cc = q.popleft()
                        curr += 1
                        for direction in directions:
                            nr = cr + direction[0]
                            nc = cc + direction[1]
                            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                                q.append((nr,nc))
                                grid[nr][nc] = 0
                    maxArea = max(curr, maxArea)
                    curr = 0
            
        return maxArea
