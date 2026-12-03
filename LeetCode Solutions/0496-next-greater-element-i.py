# 496. Next Greater Element I (Easy)
# https://leetcode.com/problems/next-greater-element-i/

class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        #set to store values and their index O(1) lookup
        nums1Map = {}
        waiting = []
        ans = len(nums1) * [-1]

        for i, v in enumerate(nums1):
            nums1Map[v] = i
        #go through every number in numbers 2 and i plan on having waiting stack
        for num in nums2:

            while waiting and num > waiting[-1]:
                ans[nums1Map[waiting[-1]]] = num
                waiting.pop()


            if num in nums1Map:
                waiting.append(num)

        return ans
