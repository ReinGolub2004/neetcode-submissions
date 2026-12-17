# 90. Subsets II (Medium)
# https://leetcode.com/problems/subsets-ii/

class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        # 0 1 2 3
        #[1,2,3,4]

        nums.sort()
        n = len(nums)
        subsets = set()
        result = []

        def dfs(path, start):
            subsets.add(tuple(path))

            if start < n:

                for i in range(start, n):
                    path.append(nums[i])
                    dfs(path, i+1)
                    path.pop()



        dfs([], 0)
        for t in subsets:
            result.append(list(t))

        return result
