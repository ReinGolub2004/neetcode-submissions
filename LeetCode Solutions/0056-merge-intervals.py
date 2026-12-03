# 56. Merge Intervals (Medium)
# https://leetcode.com/problems/merge-intervals/

class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        #initialize a result list
        result = []

        #sort intervals
        intervals.sort()
        start = -1
        end = -1
        currEnd = -1
        currStart = -1

        #handle edge case of there being only one given intervals
        if len(intervals) <= 1:
            return intervals

        #for loop for interval in intervals
        for i in range(len(intervals)):
            
            start = intervals[i][0]
            end = intervals[i][1]

            if currEnd >= start and end >= currEnd:
                currEnd = end
            
            elif currEnd < start:
                result.append([currStart, currEnd])
                currStart = start
                currEnd = end
            
        result.append([currStart, currEnd])
        return result[1:len(result)]
           
        #i  s  e   cs  ce   
        #0  1  4    1   4
        #1  2  3    1   4 
        #2  4  8    1   8
        #3  9  11   9   11
