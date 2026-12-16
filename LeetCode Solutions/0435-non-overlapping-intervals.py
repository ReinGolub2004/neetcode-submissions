# 435. Non-overlapping Intervals (Medium)
# https://leetcode.com/problems/non-overlapping-intervals/

class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        
       #[[1,2], [2,3], [3,4], [1,3]]

       #sort by end 
       #[1,2] [2,3], [1,3] [3,4]

        intervals.sort(key = lambda x: x[1])
        prevEnd = float('-inf')
        cnt = 0

        for start, end in intervals:
            if prevEnd > start: #1 < -inf no
                cnt += 1
            else:    
                prevEnd = end 

        return cnt

        
#trace  prevEnd start end cnt
#[1,2]    -inf    1    2   0
#[2,3]     2      2    3   0
#[1,3]     3      1    3   1
#[3,4]     3      3    4   1
