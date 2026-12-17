# 57. Insert Interval (Medium)
# https://leetcode.com/problems/insert-interval/

class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        #given arr of non oveerlapping intervals ascending order
        #new interval start end that represents the start and end of another interval
        #overlapping means they share atleast one point
        #we want to merge new intervals into original intervals

        #[1,  3]   [6,9]
        #   [2,  5]
        #
        #we have to check if inserted interval falls into any of the ranges
        #create new merged interval and check against rest of input list
        #overlapping definitions

        #start is in the range
        #newStart > start and newStart < end
        #newStart = start
        #newEnd = max (end, currEnd)


        #or

        #end is in the range
        #newEnd > start and newEnd < end
        #newStart = min(start, currStart)
        #newEnd = end

        #else append

        #[1,2],            [12,16]
        #        [3    10]
        result = []
        flag = 0
        newStart, newEnd = newInterval[0], newInterval[1]
        for start, end in intervals:

            if newStart >= start and newStart <= end:
                newStart = start
                newEnd = max(end, newEnd)

            elif newEnd >= start and newEnd <= end:
                newEnd = end
                newStart = min(start, newStart)

            elif start > newStart and end < newEnd:
                continue

            elif newStart < start and newEnd < start:
                result.append([newStart, newEnd])
                result.append([start, end])
                newStart = float('inf')
                newEnd = float('inf')
                flag = 1

            else:
                result.append([start, end])

            #[1,2] [3,8]
        if flag == 0:
            result.append([newStart, newEnd])

        return result
