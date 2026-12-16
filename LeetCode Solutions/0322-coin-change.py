# 322. Coin Change (Medium)
# https://leetcode.com/problems/coin-change/

class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        #treat like staircase problem - hops are coins instead of 1, 2
        dp = [float('inf')] * (amount + 1)
        dp[0] = 0

        for i in range(amount):
            for coin in coins:
                if i + coin <= amount:
                    dp[i + coin] = min(dp[i + coin], dp[i] + 1)
        if dp[amount] == float('inf'):
            return -1
        else:
            return dp[amount]
