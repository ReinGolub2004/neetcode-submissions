# 2406. Divide Intervals Into Minimum Number of Groups (Medium)
# https://leetcode.com/problems/divide-intervals-into-minimum-number-of-groups/

class Solution:
    def minGroups(self, intervals: list[list[int]]) -> int:
        #input 2d arr #INCLUSIVE [l, r]

        # [1,    5]      [5,   10]
        #   [2,3]          [6,8]
        #[1                      10]

        #any time there is overlap we add a group
        #    [3,  5] [6, 8]
        #[1,    4][5,      10]
        #[1,               9]

        #maximum amount of intervals that overlap at one time period

        #1 2 3 4 5 6 7 8 9 10
        #1 1 1 1 1 1 1 1 1 0
        #2 2 2 2 1 1 1 1 1 0
        #2 2 3 3 2 1 1 1 1 0
        #2 2 3 3 3 2 2 2 2 1
        #[[5,10],[6,8],[1,5],[2,3],[1,10]]
        #1 2 3 4 5 6 7 8 9 10 11
        #0 0 0 0 1 1 0 0 -1 0 -1
        #1        -1
        #  1  -1
        #1                    -1

        #
        prefix = [0] * 1000002
        maxEnd = 0
        for start, end in intervals:
            maxEnd = max(maxEnd, end)
            prefix[start] += 1
            prefix[end + 1] -= 1

        best = 1
        intSum = 0
        for i in range(maxEnd + 1):
            intSum += prefix[i]
            best = max(intSum, best)

        return best
