# 53. Maximum Subarray (Medium)
# https://leetcode.com/problems/maximum-subarray/

class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        # 2, -1, -3, 4, -1, 2, 1, -5, 4
        # l   r              
        # 2   1   0  4   3  5  6   1  5 

        windowSum = 0
        l = 0
        maxSum = float('-inf')

        for r in range(len(nums)):
            
            windowSum += nums[r]
            maxSum = max(windowSum, maxSum)

            if windowSum < 0:
                windowSum = 0
                l = r
        return maxSum
