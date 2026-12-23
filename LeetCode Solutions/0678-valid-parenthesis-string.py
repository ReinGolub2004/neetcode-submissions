# 678. Valid Parenthesis String (Medium)
# https://leetcode.com/problems/valid-parenthesis-string/

class Solution:
    def checkValidString(self, s: str) -> bool:
        #given a string of ( ) and *
        #return bool true or false

        #stack we append "(" pop for ) 
        #if we cant pop add to ) count
        #also have asterisk count ((()))*())
        openStack = []
        astStack = []

        for i in range(len(s)):
            if s[i] == "(":
                openStack.append(i)
            
            elif s[i] == ")":
                if openStack:
                    openStack.pop()
                elif astStack:
                    astStack.pop()
                else:
                    return False


            else:
                astStack.append(i)

        while openStack:
            if not astStack:
                return False

            if astStack[-1] > openStack[-1]:
                astStack.pop()
                openStack.pop()
            else:
                return False

        return True
