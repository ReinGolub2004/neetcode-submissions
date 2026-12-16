# 162. Find Peak Element (Medium)
# https://leetcode.com/problems/find-peak-element/

class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        r = len(nums) - 1
        l = 0

        while l < r:
            mid = (l + r) // 2

            if nums[mid] < nums[mid + 1]:
                l = mid + 1

            else:
                r = mid
        
        return l
