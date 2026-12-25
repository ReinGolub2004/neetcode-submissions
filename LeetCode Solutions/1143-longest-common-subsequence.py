# 1143. Longest Common Subsequence (Medium)
# https://leetcode.com/problems/longest-common-subsequence/

class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        #input: two strings only lowercase english letters 26 possible combinations
        #output length of longest common subsequence


        #subsequence is defined as same relative order (you can delete elements in between nodes)



        #we only need to return the count
        #dynamic programming
        #more specifically 2d dp

        #what is dp[i][j]?
        #longest using anything up to [i][j]

                #i
        #0 1 2 3 4
        #a b c d e

        #j
        #0 1 2
        #a c e

        #  0 1 2
        #0[1,1,1]
        #1[1,1,1]
        #2[1,2,2]
        #3[1,2,2]
        #4[1,2,3]

        #i
        #0 1 2 3 4
        #a b c d e

        #j
        #0 1 2
        #a c e
        rows = len(text1)
        cols = len(text2)

        dp = [[0] * (cols + 1) for _ in range(rows + 1)]

        for i in range(rows):
            for j in range(cols):
                if text1[i] == text2[j]:
                    dp[i][j] = dp[i - 1][j - 1] + 1
                else:
                    dp[i][j] = max(dp[i-1][j], dp[i][j-1])



        return dp[rows - 1][cols - 1]
