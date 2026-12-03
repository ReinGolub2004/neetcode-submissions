# 167. Two Sum II - Input Array Is Sorted (Medium)
# https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/

class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:

        result = []
        r = len(numbers) - 1
        l = 0

        while r > l:

            if numbers[r] + numbers[l] < target:
                l += 1

            if numbers[r] + numbers[l] > target:
                r -= 1
            
            if numbers[r] + numbers[l] == target:
                result.append(l + 1)
                result.append(r + 1)
                return result
