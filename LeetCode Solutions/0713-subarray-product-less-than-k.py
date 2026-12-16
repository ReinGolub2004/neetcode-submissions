# 713. Subarray Product Less Than K (Medium)
# https://leetcode.com/problems/subarray-product-less-than-k/

class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        l = 0
        product = 1
        count = 0
        if k <= 1:
            return 0

        for r in range(len(nums)):
            product *= nums[r]

            while product >= k:
                product //= nums[l]
                l += 1

            count += r - l + 1  
            
        return count
