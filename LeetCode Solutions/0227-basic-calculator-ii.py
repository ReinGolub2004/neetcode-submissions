# 227. Basic Calculator II (Medium)
# https://leetcode.com/problems/basic-calculator-ii/

class Solution:
    def calculate(self, s: str) -> int:

        #44 + 24 * 10
        #mult and division pass

        #how can we simplify this string to make operations easier
        #split string into tokens

        opSet = {"-", "+", "/", "*"}
        for op in "+-*/":
            s = s.replace(op, " " + op + " ")

        tokens = s.split()
        #tokens = [44, +, 24, *, 10, *,  5,]
        #2 passes do mult and div first

        stack = []
        op = False

        for val in tokens:

            if stack and stack[-1] not in opSet and val not in opSet:
                v1 = stack.pop()

                if op == "/":
                    new = int(v1) // int(val)

                elif op == "*":
                    new = int(v1) * int(val)

                stack.append(new)
                op = False

            elif val == "+":
                stack.append("+")

            elif val == "-":
                stack.append("-")

            elif val == "*":
                op = "*"

            elif val == "/":
                op = "/"

            else:
                stack.append(val)

        result = []
        op = False
        for val in stack:
            if result and val not in opSet:
                val1 = result.pop()
                if op == "+":
                    new = int(val1) + int(val)

                elif op == "-":
                    new = int(val1) - int(val)

                result.append(new)
                op = False

            elif val == "+":
                op = "+"

            elif val == "-":
                op = "-"

            else:
                result.append(val)

        return int(result[-1])

        #add and sub pass
