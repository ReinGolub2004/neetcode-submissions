# 452. Minimum Number of Arrows to Burst Balloons (Medium)
# https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/

class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:

        #[[1,2],[2,5],[2,6],[4,8],[5,8],[8,9]]
        #* *
        #  * * * *
        #  * * * * *
        #      * * * * *
        #        * * * *
        #              * *
        #  ^           ^
        #1 2 3 4 5 6 7 8 9

        #[[1,2],[3,4],[5,6],[7,8]]
        #* *
        #    * *
        #        * *
        #            * *
        #1 2 3 4 5 6 7 8

        points.sort(key = lambda x : x[1])
        arrows = 0
        stack = []
        for start, end in points:

            if not stack:
                stack.append(end)

            elif end >= stack[-1] >= start:
                continue

            else:
                stack.pop()
                arrows += 1
                stack.append(end)

        if stack:
            arrows += 1

        return arrows

        #[[1,2],[3,4],[5,6],[7,8]]
        #* *
        #    * *
        #        * *
        #            * *
        #1 2 3 4 5 6 7 8
