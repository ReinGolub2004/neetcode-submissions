# 540. Single Element in a Sorted Array (Medium)
# https://leetcode.com/problems/single-element-in-a-sorted-array/

class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        #0  1  2  3  4  5  6  7  8
        #1, 1, 2, 3, 3, 4, 4, 8, 8

        #first even second odd in sorted array of duplicates UNTIL we reach the element out of place

        #0  1  2  3  4   5  6
        #3, 3, 7, 7, 10, 11 11
        #l        m          r
        #we know that if the element to the left of mid is the same than we move l to mid + 1


        #0 1 2 3 4 5  6
        #3 3 4 7 7 11 11
        #l     m       r
        #if the element to the right of mid is equal to mid then we move right to mid -1

        #else handle -> we know we have reached the target

        #thinking of the case where mid IS the bad element
        #0 1 2 3 5
        #3 3 4 5 5
        #l   m   r
        #else

         #if the element to the left of mid is the same than we move l to mid + 1
         #if the element to the right of mid is equal to mid then we move right to mid -1
         #else handle -> we know we have reached the target

         #0  1  2  3  4   5   6
         #3, 3, 7, 7, 10, 11, 11

         #l        m           r
         #            r
         #            m

        r = len(nums) - 1
        l = 0

        #handle edge case -> 1 input
        if len(nums) == 1:
            return nums[0]


        def is_even(num):
            return num % 2 == 0

        def is_odd(num):
            return num % 2 != 0

        while l <= r:
            mid = (l + r) // 2

            if mid > 0 and nums[mid] == nums[mid - 1] and is_even(mid):
                r = mid - 1

            elif mid < len(nums) - 1 and nums[mid] == nums[mid + 1] and is_even(mid):
                l = mid + 1

            elif mid < len(nums) - 1 and nums[mid] == nums[mid + 1] and is_odd(mid):
                r = mid - 1

            elif mid > 0 and nums[mid] == nums[mid - 1] and is_odd(mid):
                l = mid + 1
            else:
                return nums[mid]

        # 0 1 2 3 4 5 6 7 8      
        #[1,1,2,3,3,4,4,8,8]

        # 0 1 2 3 4 5 6 7
        #[3,3,7,7,8,9,9,11]

        #0 1 2
        #1,1,2
