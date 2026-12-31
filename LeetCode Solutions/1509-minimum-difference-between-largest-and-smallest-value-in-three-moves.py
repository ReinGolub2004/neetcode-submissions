# 1509. Minimum Difference Between Largest and Smallest Value in Three Moves (Medium)
# https://leetcode.com/problems/minimum-difference-between-largest-and-smallest-value-in-three-moves/

class Solution:
    def minDifference(self, nums: list[int]) -> int:
        #input integer arr nums[]

        #choose one element of nums and change it to any value x3

        #output: minimum difference between the largest and smallest value of nums


        #one approach would be to always make largest number smallest but that could flip if we have a lot of large nums


        #[1, 5, 0, 10, 14] 
        


        #[1, 100, 100, 200, 200, 200]

        #llr, rrl, lll, rrr

        nums.sort()
        smallest = float('inf')

        #all right
        attempt = nums[:]
        for i in range(3):
            if attempt:
                attempt.pop()

            else:
                return 0
        if not attempt:
            return 0
        smallest = min(attempt[-1] - attempt[0], smallest)

        #all left
        smallest = min(smallest, nums[-1] - nums[3])

        x = len(nums)
        smallest = min(smallest, nums[x - 2] - nums[2] )

        smallest = min(smallest, nums[x - 3] - nums[1])

        return smallest
