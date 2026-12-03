# 121. Best Time to Buy and Sell Stock (Easy)
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock/

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        currBest = 0
        l = 0
        r = 1
       
        while r < len(prices):
            
            if prices[r] < prices[l]:
                l = r
                

            elif prices[l] < prices[r] and currBest < (prices[r] - prices[l]):
                currBest = prices[r] - prices[l]

            r += 1
        return currBest
