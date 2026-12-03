# 39. Combination Sum (Medium)
# https://leetcode.com/problems/combination-sum/

class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        total = 0
        levels = len(candidates)
        combo = []
        result = []
        

        def dfs(i, combo, total):

            if total == target:
                result.append(combo)

            #right
            if i + 1 < levels and total < target:
                dfs(i + 1, combo, total)



            #left
            if total < target:
                dfs(i, combo + [candidates[i]], total + candidates[i])


        dfs(0, combo, total)
        return result
