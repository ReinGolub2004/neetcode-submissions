# 977. Squares of a Sorted Array (Easy)
# https://leetcode.com/problems/squares-of-a-sorted-array/

class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        squares = []
        flipped = []
        r = len(nums) - 1 #4
        l = 0 #0
        
        for num in nums:
            num *= num
            squares.append(num)

        while l <= r:
            if squares[r] > squares[l]:
                flipped.append(squares[r])
                r -= 1

            else:
                flipped.append(squares[l])
                l += 1
        

        flipped.reverse()
        return flipped
