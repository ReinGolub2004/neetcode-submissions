# 875. Koko Eating Bananas (Medium)
# https://leetcode.com/problems/koko-eating-bananas/

class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:

            
        #left is the smallest k
        l = 1
        #right is the largest k could be
        r = max(piles)

        validStack = []

        #check the middle to see if its fast enough to eat all the bananas
        while l <= r:
            totalTime = 0
            m = (r + l) // 2

        #algo for checking if mid works

            for pile in piles:
                pileTime = pile // m
                if pile % m != 0:
                    pileTime += 1
                totalTime += pileTime


                #if it takes to long we need to increase m
            if totalTime > h:
                l = m + 1
            else:
                r = m - 1
                validStack.append(m)



        #return the optimal hour
        return validStack[-1]
