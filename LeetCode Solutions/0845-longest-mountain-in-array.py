# 845. Longest Mountain in Array (Medium)
# https://leetcode.com/problems/longest-mountain-in-array/

class Solution:
    def longestMountain(self, arr: list[int]) -> int:
        #    [2, 1, 4, 7, 3, 2, 5]
        #    7
        #   4 3
        #  1   2

        best = 0
        up = 0
        down = 0

        for i in range(1, len(arr)):
            
            #we reach a flat part or we reach a valley --> restart
            if arr[i] == arr[i-1] or (down > 0 and arr[i] > arr[i-1]):
                down = 0
                up = 0
            #incrementer
            #up slope
            if arr[i] > arr[i-1]:
                up += 1
            #down slope
            if arr[i] < arr[i-1]:
                down += 1
            #if the mountain hasnt reset and theres ups and downs (valid mountain)
            if (up > 0 and down > 0):
                best = max(best, up + down + 1)

        return best
