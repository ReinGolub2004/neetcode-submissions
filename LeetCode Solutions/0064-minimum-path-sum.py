# 64. Minimum Path Sum (Medium)
# https://leetcode.com/problems/minimum-path-sum/

class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        #2d dynamic progamming aproach 
        #we chose the path with the min of dp's options
        #calculate right edge and bottom row
        rows = len(grid)
        cols = len(grid[0])
        dp = [[0] * cols for _ in range(rows)]

        #create the two known edge paths for the dp array
        r = rows - 1
        pathSum = 0
        for c in range(cols - 1, -1, -1):
            pathSum += grid[r][c]
            dp[r][c] = pathSum

        c = cols - 1
        pathSum = 0
        for r in range(rows -1, -1, -1):
            pathSum += grid[r][c]
            dp[r][c] = pathSum

        for r in range(rows - 2, -1, -1):
            for c in range(cols - 2, -1, -1):
                dp[r][c] = min(dp[r+1][c], dp[r][c+1]) + grid[r][c]

        return dp[0][0]
