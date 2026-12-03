# 11. Container With Most Water (Medium)
# https://leetcode.com/problems/container-with-most-water/

class Solution:
    def maxArea(self, height: list[int]) -> int:

        l = 0
        r = len(height) - 1
        maxArea = 0
                        #compute area between r and l
                        #keep the greater of the heights of r and l
                        #keep a maxArea that updates every pass comparing the previous and current best

        while r > l:
            distance = r - l
            area = min(height[r], height[l]) * distance
            maxArea = max(maxArea, area)

            if height[r] > height[l]:
                l += 1
            elif height[r] < height[l]:
                r -= 1
            elif height[r] == height[l]:

                if height[r-1] < height[l+1]:
                    l += 1
                else: 
                    r -= 1
                

        return maxArea
