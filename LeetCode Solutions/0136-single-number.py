# 136. Single Number (Easy)
# https://leetcode.com/problems/single-number/

class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        xor = 0

        for num in nums:
            xor ^= num

        return xor
