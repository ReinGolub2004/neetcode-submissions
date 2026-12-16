# 542. 01 Matrix (Medium)
# https://leetcode.com/problems/01-matrix/

class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        starts = deque()
        directions = [(0,1),(1,0),(-1,0),(0,-1)]
        length = 0
        rows = len(mat)
        cols = len(mat[0])
        dist = [[0] * cols for _ in range(rows)]
        seen = set()
        for r in range(rows):
            for c in range(cols):
                if mat[r][c] == 0:
                    starts.append((r,c))
        
        while starts:
            length += 1
            for _ in range(len(starts)):
                r, c = starts.popleft()

                for dr, dc in directions:
                    nr = r + dr
                    nc = c + dc
                    if (nr,nc) not in seen and 0 <= nr < rows and 0 <= nc < cols and mat[nr][nc] == 1:
                        dist[nr][nc] = length
                        seen.add((nr,nc))
                        starts.append((nr,nc))
        return dist
