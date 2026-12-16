# 198. House Robber (Medium)
# https://leetcode.com/problems/house-robber/

class Solution:
    def rob(self, nums: list[int]) -> int:
        #cant rob two adjacent houses
        #nums represents amount of money in each house
        #max amount of money without alerting police
        
        #0 1 2 3 4

        #two base cases are at the end
        if len(nums) == 1:
            return nums[0]

        if len(nums) == 2:
            return max(nums[0], nums[1])
    


        n = len(nums)
        dp = [0] * (n + 1)
        dp[n - 1] = nums[n - 1]
        dp[n - 2] = nums[n - 2]
        for i in range(n - 3, -1, -1):
            dp[i] = max(dp[i + 2], dp[i + 3]) + nums[i]
        return max(dp[0], dp[1])
