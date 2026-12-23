# 45. Jump Game II (Medium)
# https://leetcode.com/problems/jump-game-ii/

class Solution:
    def jump(self, nums: list[int]) -> int:
        #input: list of nums where nums[i] is a potential jump from index
        #output: min jumps to reach end       
        # 0 1 2 3 4
        #[2,3,1,1,4]

        #trace try dp?
        #dp[i] represents min jump amt to get to index i
        # 0 1 2 3 4
        #[2,3,1,1,4]
        #[0,*,*,*,*]
        n = len(nums)
        dp = [float('inf')] * n
        dp[0] = 0
        if len(nums) == 1:
            return 0

        for i in range(n):
            jumpL = nums[i]

            for j in range((i+1), min((i + jumpL + 1), n)):
                dp[j] = min(dp[i] + 1, dp[j])
                if j == n-1:
                    return dp[j]
