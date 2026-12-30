# 2110. Number of Smooth Descent Periods of a Stock (Medium)
# https://leetcode.com/problems/number-of-smooth-descent-periods-of-a-stock/

class Solution:
    def getDescentPeriods(self, prices: list[int]) -> int:
        #input prices i'th day represents stock price
        #one or more contiguous days where price on each day is exactly 1 lower
        #sliding window or stack potentially
        # 0 1 2 3 4 5 6 7 8 9
        #[4 3 2 1 4 5 6 7 5 4]                        5 + 3 + 2 + 1 + 0
        #                   r
        #                 l

        #[4,3] [4,3,2] [4,3,2,1] [3,2,1] [3,2] [2,1] [4] [3] [2] [1] [4]

        # 0  1
        #[2, 1] count  = 2
        # l  r

        if len(prices) == 1:
            return 1

        l = 0
        #include first digit
        count = 1

        for r in range(1, len(prices)):
            count += 1

            if (prices[r - 1] - 1) == prices[r]:
                continue

            while l < r:
                count += (r - l - 1)
                l += 1

        r += 1
        while l < r:
            count += (r - l - 1)
            l += 1

        return count
