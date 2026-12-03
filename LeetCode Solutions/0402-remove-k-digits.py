# 402. Remove K Digits (Medium)
# https://leetcode.com/problems/remove-k-digits/

class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        #initialize stack
        stack = []
        if k >= len(num):
            return '0'
        #1432219
        #1219
        for c in num:
            #if the number is smaller than the top of the stack we pop while that is true
            while stack and c < stack[-1] and k != 0:
                stack.pop()
                k -= 1
            stack.append(c)


        while k != 0:
            stack.pop()
            k -= 1
            


        result = "".join(stack)
        result = result.lstrip("0")
        return result if result else "0"
