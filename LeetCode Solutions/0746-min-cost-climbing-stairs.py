# 746. Min Cost Climbing Stairs (Easy)
# https://leetcode.com/problems/min-cost-climbing-stairs/

class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        #try memoization approach
        #top = len(cost)
        #memo = {}

        #def dfs(step):
            #if step in memo:
                #return memo[step]

            #if top - 1 == step:
                #memo[step] = cost[step]
                #return cost[step]

            #if top - 2 == step:
                #memo[step] = cost[step]
                #return cost[step]

            #price = min(dfs(step + 1), dfs(step + 2))
            
            #memo[step] = price + cost[step]
            #return price + cost[step]

        #return min(dfs(0), dfs(1))


        #try dp approaech
        n = len(cost)
        dp = [0] * n

        dp[n-1] = cost[n-1]
        dp[n-2] = cost[n-2]

        for i in range(n-3, -1, -1):
            dp[i] = min(dp[i+1], dp[i+2]) + cost[i]
        return min(dp[0], dp[1])
