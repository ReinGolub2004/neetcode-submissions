# 503. Next Greater Element II (Medium)
# https://leetcode.com/problems/next-greater-element-ii/

class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        #initialize stack
        stack = []
        #initialize a result list where initial value is negative one
        result = [-1] * len(nums)
        #go through the list of nums and store them in the stack as index value tuples
        for index, num in enumerate(nums):
        #if the stack is empty or the element in there is greater than it add it to the stack
            if not stack or stack[-1][1] >= num:
                stack.append((index,num))
        #if the element in the stack is less than the current number pop the stack while its greater than the top or has numbers
            elif stack[-1][1] < num:
                while stack and stack[-1][1] < num:
                    i, n = stack.pop()
                    result[i] = num
                stack.append((index,num))

        
        #re loop through the nums list and pop the stack if its greater than the top of the stack
        #leftover things in the stack we dont need to worry about because result is initialized as negative ones    
        for num in nums:
            while stack and num > stack[-1][1]:
                i, n = stack.pop()
                result[i] = num

        #return the result
        return result
