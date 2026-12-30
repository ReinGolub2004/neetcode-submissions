# 740. Delete and Earn (Medium)
# https://leetcode.com/problems/delete-and-earn/

class Solution:
    def deleteAndEarn(self, nums: list[int]) -> int:

        #input: integer array nums (1, 10000) up to 20000 long

        #nums[i] points per delete but you have to delete every element equal to nums[i] + - 1

        #nums = [2, 2, 3, 3, 3, 4]

        #        1 2 3 4

        #prefix [0 4 9 4]

        prefix = [0] * (max(nums) + 1)

        for num in nums:
            prefix[num] += num

        dp = [0] * (max(nums) + 1)

        #[0, 4, 9, 4, 2, 9, 0, 8]

        # 0  1  2  3  4  5  6  7
        #[0, 4, 9, 9, 11,18,18,26]

        for i in range(len(dp)):

            dp[i] = max(dp[i - 1], dp[i - 2] + prefix[i])

        return dp[-1]
