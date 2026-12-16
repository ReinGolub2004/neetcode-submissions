# 62. Unique Paths (Medium)
# https://leetcode.com/problems/unique-paths/

class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
            
        #memo = {}
        #base cases are right col, bottom row all having only one path
        #fill in bottom memo
        
        #def dfs(r, c):
            #if (r,c) in memo:
                #return memo[(r,c)]
            #if r == m - 1:
                #memo[(r,c)] = 1
                #return 1
            #if c == n - 1:
                #memo[(r,c)] = 1
                #return 1

            #down = r + 1
            #right = c + 1

            #paths = dfs(down,c) + dfs(r, right)
            #memo[(r,c)] = paths
            #return paths

        #return dfs(0,0)


        #dp approach
        #edge cases
        if n == 1 or m == 1:
            return 1

        dp = [[0] * n for _ in range(m)]

        #base cases
        #bottom row r = m - 1
        r = m - 1
        for c in range(n):
            dp[r][c] = 1
    
        #right column
        c = n - 1
        for r in range(m):
            dp[r][c] = 1

        #dp loop
        for r in range(m - 2, -1, -1):
            for c in range(n - 2, -1, -1):
                dp[r][c] = dp[r + 1][c] + dp[r][c + 1]

        return dp[0][0]
