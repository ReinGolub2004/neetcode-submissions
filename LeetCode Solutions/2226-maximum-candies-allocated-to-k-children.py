# 2226. Maximum Candies Allocated to K Children (Medium)
# https://leetcode.com/problems/maximum-candies-allocated-to-k-children/

class Solution:
    def maximumCandies(self, candies: list[int], k: int) -> int:
        if sum(candies) < k:
            return 0
        
        r = max(candies)
        l = 1

        def checkCandies(value):
            count = 0
            for c in candies:
                amt = c // value
                count += amt
                if count >= k:
                    return True
            return False

        #find the rightmost value that works
        while l < r:

            mid = (l + r + 1) // 2

            if not checkCandies(mid):
                r = mid - 1
            else:
                l = mid

        return l
