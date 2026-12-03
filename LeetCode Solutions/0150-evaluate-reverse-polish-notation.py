# 150. Evaluate Reverse Polish Notation (Medium)
# https://leetcode.com/problems/evaluate-reverse-polish-notation/

class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        #[4, 13, 5, /, +]
        # 4, (13, 5) /
        #13/5 = 2
        #4, 2 +
        #(4 + 2) = 6

        #-7 // 2 -> -4 so we need 


        #stack
        stack = []
        

        #set of tokens that are operators so we can check as we go through tokens
        operator = {'+', '-', '/', '*'}
        #2, 1, +, 3, *
        #3 

        #for loop that goes through all the tokens
        for token in tokens:
            if token in operator:
                r = stack.pop()
                l = stack.pop()

                if token == '*':
                    multiplied = r * l
                    stack.append(multiplied)

                if token == '+':
                    added = r + l
                    stack.append(added)

        #design division and subtraction -> order matters
                if token == '-':
                    subtracted = l - r
                    stack.append(subtracted)
                

                if token == '/':
                    divided = int(l / r)
                    stack.append(divided)
            
            else:
                stack.append(int(token))
            
        return stack[-1]
