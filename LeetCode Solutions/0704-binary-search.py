# 704. Binary Search (Easy)
# https://leetcode.com/problems/binary-search/

class Solution:
    def search(self, nums: list[int], target: int) -> int:

        #[1 0 3 5 9 12]
        # l          r

        
        l = 0
        r = len(nums) - 1

        while l <= r:
            m = (r + l) // 2

            if nums[m] < target:
                l = m + 1
 
            
            elif nums[m] > target:
                r = m - 1

            else:
                return m



        return -1
