# 1631. Path With Minimum Effort (Medium)
# https://leetcode.com/problems/path-with-minimum-effort/

class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        #dijkstra
        rows = len(heights)
        cols = len(heights[0])
        target = (rows - 1, cols - 1)
        h = [(0, 0, 0)]
        directions = [(0,1),(1,0),(-1,0), (0,-1)]
        largest = 0
        seen = set()
        #format [abs dif, row, col]
        while h:
            ab, r, c = heapq.heappop(h)
            if (r,c) in seen:
                continue
            seen.add((r,c))
            largest = max(largest, ab)

            if r == (rows - 1) and (c == cols - 1):
                return largest

            for dr, dc in directions:
                nr = r + dr
                nc = c + dc
                if (nr,nc) not in seen and 0 <= nr < rows and 0 <= nc < cols:
                    diff = abs(heights[r][c] - heights[nr][nc])
                    heapq.heappush(h, (diff, nr, nc))
