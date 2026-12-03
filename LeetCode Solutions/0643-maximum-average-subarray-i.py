# 643. Maximum Average Subarray I (Easy)
# https://leetcode.com/problems/maximum-average-subarray-i/

class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        #Fixed window problem
        #[1, 12, -5, -6, 50, 3]
        # l   r   r  r
        # 0   1   2   3   4  5    

        l = 0
        windowSum = 0
        maxSum = float('-inf')

        for r in range(len(nums)):
            windowSum += nums[r]

            if r - l > k - 1:
                windowSum -= nums[l]
                l += 1
            
            if r - l == k - 1:
                maxSum = max(maxSum, windowSum)

        return maxSum / k
