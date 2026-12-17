# 213. House Robber II (Medium)
# https://leetcode.com/problems/house-robber-ii/

class Solution:
    def rob(self, nums: list[int]) -> int:
    #cant rob nums[0] AND nums[n]
    #so we can either start from house 1 OR house of 2 make this array non circular
    #try both

        #[1,2,3,1,4,12,3,4,5] without end

        #[2,3,1,4,12,3,4,5,9] without start

        #build an algorithm that can try either of these
        if len(nums) == 1:
            return nums[0]

        def alg(arr):
            n = len(arr)
            dp = [0] * (n + 1)
            dp[0] = arr[0]

            for i in range(1,n):
                dp[i] = max(dp[i-1], dp[i-2] + arr[i])

            return dp[n - 1]

        n = len(nums)
        first = nums[1:]
        second = nums[:n-1]

        return max(alg(first), alg(second))
