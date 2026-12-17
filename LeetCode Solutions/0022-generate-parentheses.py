# 22. Generate Parentheses (Medium)
# https://leetcode.com/problems/generate-parentheses/

class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
#2
#                        (
#             ((                   ()
#         x       (()          ()(        x
#    x       x   x    (())   x    ()(   x   x
        result = []
        def dfs(openCnt, closeCnt, s):

            if openCnt == n and closeCnt == n:
                result.append(s)

            elif s[-1] == '(' and openCnt <= n:

                dfs((openCnt + 1), closeCnt, (s + '('))

                dfs(openCnt, (closeCnt + 1), (s + ')'))

            elif s[-1] == ')':
                if openCnt > closeCnt:
                    dfs(openCnt, (closeCnt + 1), (s + ')'))
                if openCnt <= n:
                    dfs(openCnt + 1,closeCnt,s+'(' )

        dfs(1, 0, '(')
        return result

#                  (
#         ((                ()
#  x            (()     ()(      x
#             x    (())  ()(
