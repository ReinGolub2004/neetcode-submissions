# 448. Find All Numbers Disappeared in an Array (Easy)
# https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/

class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        ##completedSet = set(range(1, len(nums) + 1))
        ##tempSet = set(nums)
        ##result = []
        ##for num in completedSet:
            ##if num not in tempSet:
                ##result.append(num)
        ##return result
        result = []

        for i in range(len(nums)): # i = 0, 1, 2, n-1
            temp = abs(nums[i]) - 1
            if nums[temp] > 0:
                nums[temp] *= -1
        for i, n in enumerate(nums):
            if n > 0:
                result.append(i+1)
        return result
