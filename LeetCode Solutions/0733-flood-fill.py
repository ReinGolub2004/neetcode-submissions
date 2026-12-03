# 733. Flood Fill (Easy)
# https://leetcode.com/problems/flood-fill/

from collections import deque

class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        #initialize directions
        #initialize the bounds of the grid so we dont go out of bounds 
        directions = [(1,0), (0,1), (-1, 0), (0, -1)]
        rows = len(image)
        cols = len(image[0])
        q = deque()
        original = image[sr][sc]
        #if statement comparing color to original color of sr sc handling edge case -> we return image right away
        if image[sr][sc] == color:
            return image
        #BFS algorithm section
        image[sr][sc] = color
        q.append((sr,sc))

        while q:
            r, c = q.popleft()
            for direction in directions:
                nr = r + direction[0]
                nc = c + direction[1]
                if 0 <= nr < rows and 0 <= nc < cols and image[nr][nc] == original:
                    image[nr][nc] = color
                    q.append((nr,nc))
                    

         #0 1 2         #queue (0,1) , (1,0)
       #0 1 1 1
       #1 1 2 0
       #2 1 0 1
        return image
