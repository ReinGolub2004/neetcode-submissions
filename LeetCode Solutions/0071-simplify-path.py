# 71. Simplify Path (Medium)
# https://leetcode.com/problems/simplify-path/

class Solution:
    def simplifyPath(self, path: str) -> str:
        #stack? o(n) travel through string
        #"/" to any amt is treated as a single slash

        #"..." any seq of dots more than 2 in a row is treated as a file/directory

        #".." go back one folder

        #"." stay where you are

        #""

        #example
        #/a/b/../c//./d

        #/ a / b /

        stack = []
        dotCnt = 0
        charCnt = 0

        for char in path:

            if char == ".":
                dotCnt += 1
                stack.append(char)

            elif char == "/":

                #ignore blank space
                if stack and stack[-1] == "/":
                    continue

                #found a path
                if stack and stack[-1] != "/":

                    #go back to prev directory
                    if charCnt == 0 and dotCnt == 1:

                        #pop off dot and previous slash
                        stack.pop()
                        stack.pop()

                    elif charCnt == 0 and dotCnt == 2:
                        #pop off /..

                        stack.pop()
                        stack.pop()
                        stack.pop()
                        while stack and stack[-1] != "/":
                            stack.pop()

                        #pop off last /
                        if stack:
                            stack.pop()

                charCnt = 0
                dotCnt = 0
                stack.append(char)

            else:
                stack.append(char)
                charCnt += 1

        if len(stack) > 1 and stack[-1] == "/":
            stack.pop()

        elif stack[-1] == ".":
            if dotCnt == 2 and charCnt == 0:
                stack.pop()
                stack.pop()
                stack.pop()
                while stack and stack[-1] != "/":
                    stack.pop()

                if stack:
                    stack.pop()

            elif dotCnt == 1 and charCnt == 0:
                stack.pop()
                stack.pop()

        if not stack:
            return "/"

        return "".join(stack)

        #/../
        #
