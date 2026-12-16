# 15. 3Sum (Medium)
# https://leetcode.com/problems/3sum/

class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
      

        nums.sort()
        last = {v: i for i, v in enumerate(nums)}   # value -> last index
        res = []
        n = len(nums)
        for i in range(n - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            for j in range(i + 1, n - 1):
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue
                need = -(nums[i] + nums[j])
                if last.get(need, -1) > j:
                    res.append([nums[i], nums[j], need])
        return res
