# 34. Find First and Last Position of Element in Sorted Array (Medium)
# https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/

class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:


        #0 1 2 3 4 5 6 7  8  9
        #5 7 8 8 8 8 8 9 10 12
        #l       m           r

        inNums = False
        l = 0
        r = len(nums) - 1
        
        #check if element is in array
        while l <= r:
            mid = (l + r) // 2
            if nums[mid] > target:
                r = mid - 1
            elif nums[mid] < target:
                l = mid + 1
            else:
                inNums = True
                break


        if inNums != True:
            return [-1, -1]
        


        #how we find the first smaller element
        l = 0
        r = len(nums) - 1
        while l <= r:
            mid = (l +r ) // 2
            if nums[mid] >= target:
                r = mid - 1
            elif nums[mid] < target:
                l = mid + 1
        leftBound = r + 1

        #find the first larger element
        l = 0
        r = len(nums) - 1

        while l <= r:
            mid = (l + r) // 2
            if nums[mid] <= target:
                l = mid + 1
            elif nums[mid] > target:
                r = mid - 1
        rightBound = l - 1

        return [leftBound, rightBound]
