# 1482. Minimum Number of Days to Make m Bouquets (Medium)
# https://leetcode.com/problems/minimum-number-of-days-to-make-m-bouquets/

class Solution:
    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        #m is the amount of flowers we need to bloom
        #values in bloomDay represent when that flower blooms
        #k is the size of the boquet, how many in a row
        #we need m boquets of size k

        def checkBoquets(day):
            boquets = 0
            count = 0
            for i in range(len(bloomDay)):
                if bloomDay[i] <= day:
                    count += 1
                    if count == k:
                        boquets += 1
                        count = 0
                else:
                    count = 0




            if boquets >= m:
                return True

            return False

        if not checkBoquets(max(bloomDay)):
            return -1
        
        #build a binary search algorithm which checks days, we want the first instance of true
        l = 1
        r = max(bloomDay)
        while l < r:
            mid = (l + r) // 2

            #if its not valid we go right
            if not checkBoquets(mid):
                l = mid + 1

            #if its valid we go left    
            else:    
                r = mid
        return l
