# 1162. As Far from Land as Possible (Medium)
# https://leetcode.com/problems/as-far-from-land-as-possible/

class Solution:
    def maxDistance(self, grid: list[list[int]]) -> int:
        #initialize directions
        #manhattan so only 4 directions
        directions = [(0,1), (1,0), (-1,0), (0,-1)]
        

        #initialize a queue
        q = deque()
        distance = -1

        #find the indices of all ones and add them to a queue
        for r in range(len(grid)):
            for c in range(len(grid)):
                if grid[r][c] == 1:
                    q.append((r,c))

        #if the len(q) == nxn than we know its all ones return -1
        #if the len(q) == 0 than its all water so we also return -1

        if len(q) == len(grid) * len(grid):
            return -1

        if len(q) == 0:
            return -1

        #while loop that runs while theres a q
        while q:
        #for _ in range len(q)
            for _ in range(len(q)):
                r, c = q.popleft()
                for rd, cd in directions:
                    nr = r + rd
                    nc = c + cd
                    if 0 <= nr < len(grid) and 0 <= nc < len(grid) and grid[nr][nc] == 0:
                        q.append((nr,nc))
                        grid[nr][nc] = 1
            distance += 1

        return distance




        #return the distance
