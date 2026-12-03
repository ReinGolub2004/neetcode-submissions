# 153. Find Minimum in Rotated Sorted Array (Medium)
# https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/

class Solution:
    def findMin(self, nums: list[int]) -> int:
        
        
        
        #0 1 2 3 4 5 6
        #4 5 6 7 0 1 2
        #        l  
                #r
                #m
        
        
        #if mid is greater than right value
        #l = mid + 1

        #if mid is less than the right value
        #r = mid - 1

        #else return val[mid]

        #0 1 2 
        #3 1 2
        #l r 
        #  l

        l = 0
        r = len(nums) - 1
        while l < r:
            mid = (l + r) // 2

            if nums[mid] > nums[r]:
                l = mid + 1
            else:
                r = mid

        return nums[l]
