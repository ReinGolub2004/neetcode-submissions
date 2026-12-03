# 84. Largest Rectangle in Histogram (Hard)
# https://leetcode.com/problems/largest-rectangle-in-histogram/

class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        #[2, 1, 5, 6, 2, 3]
    #i   #v   #streches left to   #stretches right to   width  area
    #0    2         self                   self            1     2
    #1    1         index 0                index 5         6     6
    #2    5         self                   index 3         2     10              
    #3    6         self                   self            1     6
    #4    2         index 2                index 5         4     8
    #5    3         self                   self            1     3

    #(2, 0)  empty stack -> append it calculate area 

    #(1, 1)  

    #(5, 2) -> if stack[-1] < height[i] -> left bound is height[i] index ,stack append
    #(6, 3) -> if stack[-1] < height[i] -> left bound is height index, stack append

    #(2,4) pop stack area = stack[-1] * diff in indices
    
    #until empty stack or stack[-1] is less than height[i], stack[-1] is now left index of height[i] append height i 


    #leftover stack (1,1), (2,4), (3,5)
    #right = stack[-1][0] + 1
    #while stack:
    #idx, h = stack.pop()
    #area = (h * (right - stack[-1][0] - 1))
    
        #initialize stack
        stack = []
        #initialize maxarea
        maxArea = 0

        if len(heights) == 1:
            return heights[0]

        for i, height in enumerate(heights):
            
            
            while stack and stack[-1][1] > height:
                i2, h2 = stack.pop()
                if not stack:
                    maxArea = max(maxArea, i*h2)


                else:
                    width = i - stack[-1][0] - 1
                    maxArea = max(maxArea, width*h2)
            
            stack.append((i, height))
        
        
        if stack:
            right = stack[-1][0] + 1
            while stack:
                i, h = stack.pop()


                if not stack:
                    maxArea = max(maxArea, (right)*h)


                else:
                    width = right - stack[-1][0] - 1
                    maxArea = max(maxArea, width*h)

        return maxArea

            



            #(0,2) (1,1) (2,5) (3,6) (4,2) (5,3)

            #(1,1) (4,2) (5,3)  
            #right = 6
            #left = next thing in the stack

            #(5,3) #right = 6
            #       left = stack[-1][0] = 4 6 - 4 - 1 = 1*3
            #(4,2) #right = 6
            #       left = stack[-1][0] = 1
            # width = 6 - 1 - 1 = 4
            #(1,1) # right = 6
