# 1266. Minimum Time Visiting All Points (Easy)
# https://leetcode.com/problems/minimum-time-visiting-all-points/

class Solution:
    def minTimeToVisitAllPoints(self, points: list[list[int]]) -> int:
        timeCount = 0

        for i in range(len(points) - 1):
            x1, y1 = points[i]                  ## ex (0,0) -> (2,3)
            x2, y2 = points[i + 1]

            xDist = abs(x2 - x1)                ## 1) xDist = 2 yDist = 3
            yDist = abs(y2 - y1)                ## 2) xDist = 1 yDist = 2
                                                ## 3) xDist = 0 yDist = 1
            while xDist or yDist:
                if xDist >= 1 and yDist >= 1:
                    xDist -= 1
                    yDist -= 1
                    timeCount += 1
                elif xDist == 0 and yDist >= 1:
                    yDist -= 1
                    timeCount += 1
                elif xDist >= 1 and yDist == 0:
                    xDist -= 1
                    timeCount += 1

        return timeCount


        ## try to optimize
            ## take the smaller of the two distances
            ## we can get the timecount by simply taking the max(xDist, yDist)
