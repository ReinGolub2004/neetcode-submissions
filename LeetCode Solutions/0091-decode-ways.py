# 91. Decode Ways (Medium)
# https://leetcode.com/problems/decode-ways/

class Solution:
    def numDecodings(self, s: str) -> int:
        #valid 0 -> dp[i] = dp[i-2]
        #valid 2 digit combo -> dp[i] dp[i-1] + dp[i-2]
        #invalid 2 digit combo -> dp[i] = dp[i-1]
        #invalid 0 -> return 0
        if s[0] == "0":
            return 0
        

        n = len(s)
        dp = [0] * (n + 1)
        dp[0] = 1
        dp[-1] = 1


        for i in range(1, n):
            
            l = s[i - 1]
            r = s[i]
            temp = l + r

            #handle cases where s[i] is zero
            if s[i] == "0":
                if int(s[i - 1]) > 2 or s[i - 1] == "0":
                    return 0

                dp[i] = dp[i - 2]
            #handle cases where current 2 are a combination
            elif s[i - 1] != "0":
                if int(temp) <= 26:
                    dp[i] = dp[i - 1] + dp[i - 2]
                else:
                    dp[i] = dp[i - 1]
            #handle the case where the current 2 are not a valid combination
            else:
                dp[i] = dp[i - 1]
        return dp[n - 1]
