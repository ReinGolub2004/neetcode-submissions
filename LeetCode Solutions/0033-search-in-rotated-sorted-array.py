# 33. Search in Rotated Sorted Array (Medium)
# https://leetcode.com/problems/search-in-rotated-sorted-array/

class Solution:
    def search(self, nums: list[int], target: int) -> int:
        #0 1 2 3 4 5 6
        #4 5 6 7 0 1 2
        #l     m     r
        #        l m r

        #know if its a correct list if on the first check r > l -> its sorted and we can do a regular binary search
        l = 0
        r = len(nums) - 1
        if nums[r] > nums[l]:
            while l <= r:

                mid = (l + r) // 2

                if nums[mid] > target:
                        r = mid - 1
                elif nums[mid] < target:
                        l = mid + 1
                else:
                    if nums[mid] == target:
                        return mid
            return -1


        else:
            while l < r:
                mid = (l + r) // 2
                
                if nums[mid] > nums[r]:
                    l = mid + 1
                else:
                    r = mid

                #we know l is the beggining of the rotate
                #binary search from 0 -> l and l - > r
                #start with binary search on the first list

            startOfValid = l
            l = 0
            r = startOfValid
            while l <= r:

                mid = (l + r) // 2

                if nums[mid] > target:
                    r = mid - 1
                elif nums[mid] < target:
                    l = mid + 1
                else:
                    if nums[mid] == target:
                        return mid

            l = startOfValid
            r = len(nums) - 1
            while l <= r:

                mid = (l + r) // 2

                if nums[mid] > target:
                    r = mid - 1
                elif nums[mid] < target:
                    l = mid + 1
                else:
                    if nums[mid] == target:
                        return mid
        return -1
                


                



        #while l < r

        #if values mid > r
        # l = mid + 1

        #else 
        # r = mid because we still have to check if mid is the messed up one

        #return l
