# 1365. How Many Numbers Are Smaller Than the Current Number (Easy)
# https://leetcode.com/problems/how-many-numbers-are-smaller-than-the-current-number/

class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        ##hashMap = {}
        ##result = []
        ##sortedNums = sorted(nums)
        ##for i, v in enumerate(sortedNums):
            ##if v not in hashMap:
                ##hashMap[v] = i
        ##for v in nums:
            ##result.append(hashMap[v])
        ##return result




        ##bucket sort solution
        count = [0] * (max(nums) + 1)
        sumArr = [0] * (max(nums) + 1)
        result = []
        for num in nums:
            count[num] += 1 ## make the count array for numbers 

        for i in range(1, max(nums) + 1):
            sumArr[i] = sumArr[i - 1] + count[i - 1] 

        for num in nums:
            result.append(sumArr[num])
        return result
