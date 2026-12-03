# 46. Permutations (Medium)
# https://leetcode.com/problems/permutations/

class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        #initialize seen set
        seen = set()
        #initialize result
        result = []
        permutation = []

        #dfs alg which takes in the seen set, the list of the current permutation, and nums
        def dfs(seen, permutation, nums):
        #if the len(permutation) == len(nums) we result.append(permutation)
            if len(permutation) == len(nums):
                result.append(permutation)
            #make sure we dont unnecisarily go through for loop when we already have a valid permutation
            if len(permutation) < len(nums):
                #for loop that goes through numbers and asks have they been seen -> if not we go down the tree
                for num in nums:
                    if num not in seen:
                        seen.add(num)
                        dfs(seen, permutation + [num], nums)
                        seen.remove(num)
                        
        
        #call dfs with an empty list 
        dfs(seen, permutation, nums)
        return result
        #return result list
