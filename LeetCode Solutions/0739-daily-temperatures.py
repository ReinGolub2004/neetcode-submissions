# 739. Daily Temperatures (Medium)
# https://leetcode.com/problems/daily-temperatures/

class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:

        ans = len(temperatures) * [0]
        waiting = []

        

        #for loop that goes through every index of daily temps
        for i in range(len(temperatures)):
            
            #compare current temp with top of waiting stack
            while waiting and waiting[-1][0] < temperatures[i]:
                #pop the element on top of waiting stack and get it into ans array
                ans[waiting[-1][-1]] = i - waiting[-1][-1]
                waiting.pop()

            waiting.append((temperatures[i], i))
        
        return ans
