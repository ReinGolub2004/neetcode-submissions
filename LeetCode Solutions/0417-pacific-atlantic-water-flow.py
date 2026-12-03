# 417. Pacific Atlantic Water Flow (Medium)
# https://leetcode.com/problems/pacific-atlantic-water-flow/

class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        
        #do a bfs from every cell and check O((mxn)squared)
        #we can optimize this by whenever we do a bfs if it cant reach both oceans than every cell that we visited doesnt have to be checked
        #we can mark it as seen somehow
        #if a cell can reach the ocean, and neighbor thats the same height or taller can flow into that cell.
        #start bfs at every cell that borders an ocean if either neighbor is

        rows = len(heights)
        cols = len(heights[0])
        directions = [(0,1), (1,0), (-1,0), (0,-1)]
        q = deque()
        pacific = set()
        atlantic = set()
        
        #2 sets | atlantic | pacific, these sets store (r,c)
        #how we know if something is an answer is if is in both sets

        #initialize the atlantic and pacific sets 

        #top row
        for c in range(cols):
            r = 0
            pacific.add((r,c))

        #bottom row
        for c in range(cols):
            r = rows - 1
            atlantic.add((r,c))

        #left col
        for r in range(rows):
            c = 0
            pacific.add((r,c))

        #right col
        for r in range(rows):
            c = cols - 1
            atlantic.add((r,c))
        
        #pacific set of r,c coords
        #atlantic set of r,c coords

        def bfs(seen):
            q = deque(seen)
            while q:
                r, c = q.popleft()
                for dr, dc in directions:
                    nr, nc = r + dr, c+ dc
                    if (0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in seen and heights[nr][nc] >= heights[r][c]):
                        seen.add((nr,nc))
                        q.append((nr,nc))
        bfs(pacific)
        bfs(atlantic)

        return [[r,c] for r,c in pacific & atlantic]
