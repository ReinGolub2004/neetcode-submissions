# 1249. Minimum Remove to Make Valid Parentheses (Medium)
# https://leetcode.com/problems/minimum-remove-to-make-valid-parentheses/

class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        #example 2
        #s = "a)b(c)d"
        #use a stack to hold opening brackets pop when we find its correspondant
        #if we get to a closed bracket when the stack is empty we have to remove it
        #use a set to detect empty string case where if the length of the set is 2 its valid regardless

        #example stack 

        #parenthesis stack
        stack = []
        result = [""] * len(s)
        s = list(s)

        for i, c in enumerate(s):

            if c == "(":
                stack.append(i)

            elif c == ")":
                if stack:
                    valid = stack.pop()
                    result[valid] = "("
                    result[i] = ")"
            
            else:
                result[i] = c

        return "".join(result)

        #(2,"(") #(3,"(")
