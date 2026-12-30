# 2270. Number of Ways to Split Array (Medium)
# https://leetcode.com/problems/number-of-ways-to-split-array/

class Solution:
    def waysToSplitArray(self, nums: list[int]) -> int:
        #input arr nums of length n
        #split at index i is valid if the first i + 1 elements sum > sum of last n - i - 1 elements

        #[10, 4, -8, 7]
        #[10, 14, 6, 13]
        #[            3]
        #[            -1]
        #         6   7

        #[10] [4,-8,7]

        #[10,4] [-8,7]

        #[10, 4, -8, 7]
        # 10  14  6  13

        #[2, 3, 1, 0]
        #[2, 5, 6, 6]

        #2 > 4
        #5 > 1 : yes
        #6 > 6 - 6: yes
        prefix = []
        valid = 0
        curr = 0
        for i in range(len(nums)):
            curr += nums[i]
            prefix.append(curr)

        for i in range(len(nums) - 1):
            if prefix[i] >= prefix[-1] - prefix[i]:
                valid += 1

        return valid
