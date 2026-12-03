# 78. Subsets (Medium)
# https://leetcode.com/problems/subsets/

class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        #[1,2,3]
        
        #stop if i == len(nums)
        #include add nums[i] and go to i + 1
        #go to i + 1 without adding it
        subset = []
        result = []

        def dfs(i, subset):
        #stopping condition
            if i == len(nums):
                result.append(subset)
                
            #include
            if i < len(nums):
                dfs(i + 1, subset + [nums[i]])

            
                dfs(i + 1, subset)

        dfs(0, subset)
        return result
