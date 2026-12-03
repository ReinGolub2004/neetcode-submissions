# 394. Decode String (Medium)
# https://leetcode.com/problems/decode-string/

class Solution:
    def decodeString(self, s: str) -> str:
        #    3[a]2[bc]
        # 3 [a]
        #aaa   bcbc


        #3[a2[c]]
        #3[a 2[c] ]
        #valid parenthesis type of question -> using a stack

        #trace of example 2
        #3, [, a, 2, 
        #once we get to a closing bracket we pop the closing bracket we add stuff to tempstring until we get open brack 
        #tempstring is c we pop the top of the stack and the number before and make the popped number times temp string and add that to stack
        stack = []
        temp = []
        num = 0
        tn = []

        for char in s:
            stack.append(char)

            if char == ']':
                stack.pop()
                while stack[-1] != '[':
                    c = stack.pop()
                    temp.append(c)
                temp.reverse()
                stack.pop()
                while stack and stack[-1].isnumeric():
                    n = stack.pop()
                    tn.append(n)
                tn.reverse()
                tn2 = "".join(tn)
                num = int(tn2)
                tn.clear()


            while num != 0:
                for c2 in temp:
                    stack.append(c2)
                num -= 1
            temp.clear()

        return "".join(stack)
            

      #tracing my code with example 2
      #num = 3
      #accaccacc 
      #temp = acc
