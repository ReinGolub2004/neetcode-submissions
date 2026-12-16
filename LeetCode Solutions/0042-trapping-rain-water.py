# 42. Trapping Rain Water (Hard)
# https://leetcode.com/problems/trapping-rain-water/

class Solution:
    def trap(self, height: list[int]) -> int:
        #next greater element sort of alg
        #use a stack with a tuple of value / indices
        #an element >= pops that out of the stack does indice math and fills water
        #build the case for leading zeros


        
        stack = []
        totalWater = 0
        for i, h in enumerate(height):

            while stack and h > stack[-1][0]:
                sh, si = stack.pop()
                if stack:
                    #fill length
                    l = (i - si) + (si - stack[-1][1] - 1)

                    #fill height diff sh and top of stack
                    d = min(stack[-1][0], h) - sh

                    totalWater += (l * d)

    
            stack.append((h,i))

        return totalWater

      #(4,0)(3,3)         (5,5)

    #find the fill difference of it at the element in stack before it
    #l = 1 h = 2 -> +2
    #l = 2 h = 1 -> +2
    #l = 1 h - 1 -> +1
