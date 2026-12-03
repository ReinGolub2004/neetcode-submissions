# 20. Valid Parentheses (Easy)
# https://leetcode.com/problems/valid-parentheses/

class Solution:
    def isValid(self, s: str) -> bool:
        
        openSet = {"(", "[", "{"}
        openToClose = {']' : '[', '}' : '{', ')' : '('}
        stack = []

        #if first bracket is a closing bracket we can immedietly return false

        #open brackets go into the stack

        #closing brackets are compared with the top of the stack

        #we check if there are left overs
        if len(s) < 2:
            return False

        if s[0] not in openSet:
            return False
        


        for c in s:
            if c in openSet:
                stack.append(c)
            else:
                if not stack or stack[-1] != openToClose[c]:
                    return False
                stack.pop()
        return not stack

        return True
