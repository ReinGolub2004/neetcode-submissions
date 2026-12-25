# 1834. Single-Threaded CPU (Medium)
# https://leetcode.com/problems/single-threaded-cpu/

class Solution:
    def getOrder(self, tasks: list[list[int]]) -> list[int]:

        #time -> [enqueue time, processing time]

        #minheap enque time tiebreaker processing time?

        #queue?


        #process time minheap


        #execute queue


        #build minheap by timestamp
        h = []
        i = -1
        #i know enumerate when you're reading this but i couldnt do 3 args ?
        for timestamp, duration in tasks:
            i += 1
            heapq.heappush(h, (timestamp, duration, i))

        #.  0       1.    2.    3.    4
        #[[7,10],[7,12],[7,5],[7,4],[7,2]]



        available = []
        result = []


        #figure out a way to pop everything off timestamp heap
        currTime = h[0][0]
        while h or available:


            while h and h[0][0] <= currTime:
                timestamp, duration, index = heapq.heappop(h)
                heapq.heappush(available, (duration, index))

            if not available:
                currTime = h[0][0]



            else:
                ed, ei = heapq.heappop(available)
                currTime += ed
                result.append(ei)



        return result
