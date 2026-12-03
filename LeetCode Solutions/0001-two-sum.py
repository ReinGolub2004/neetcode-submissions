# 1. Two Sum (Easy)
# https://leetcode.com/problems/two-sum/

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
       hashMap = {}
       for i, v in enumerate(nums):
        need = target - v
        if need in hashMap:
            return [hashMap[need], i]
        hashMap[v] = i
