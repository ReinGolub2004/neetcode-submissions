# 139. Word Break (Medium)
# https://leetcode.com/problems/word-break/

class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        #{leet, code}
        #leetcode
        
        #applepenapple
        #{apple, pen}
        

        #we convert make a temp list so we can index it
        #iterate i for length of s
        # 0 1 2 3 4 5 6 7 8 9
        # c a t s a n d o g s
        
        #try dynamic programming -> greedy fails
        #decide do we start at the end or start at start?
        
        #what does dp[i] mean? 
        #furthest that index can reach in s
        #a a a a a a a

        #{aaa, aaaa}
        #if a hop doesnt exist -> false

        #dp
        #0 1 2 3 4 5 6
    #   [F F T T F T T]
    #   [             ]
        wordDict = set(wordDict)
        n = len(s)
        dp = [False] * (n+1)
        dp[0] = True
        for i in range(n):
            if dp[i] == True:
                for j in range(min(i + 20, n)):
                    if s[i:j+1] in wordDict:
                        dp[j+1] = True
        
        return dp[n]


                    













    #failed greedy solution
        #temp = ""
        #newS = list(s)
        #for i in range(len(s)):
            #temp += s[i]
            #if temp in wordDict:
                #newS = s[i+1:]
                #temp = ""

        #if len(newS) == 0:
            #return True

        #return False
