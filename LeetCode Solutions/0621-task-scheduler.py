# 621. Task Scheduler (Medium)
# https://leetcode.com/problems/task-scheduler/

from collections import deque
import heapq
from collections import defaultdict
class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        maxHeap = []
        q = deque()
        time = 0
        #create a hashmap of num and count pairs
        counts = defaultdict(int)
        for num in tasks:
            counts[num] -= 1
        
        
        #A:-3 B:-3
        for i, v in counts.items():
            heapq.heappush(maxHeap, v)

        #max heap is made with the counts so now we build the rest of the algo
        #bringing in (-3,-3)

        #we need to start the while loop
        while maxHeap or q:
            time += 1

            if maxHeap:
                run = -1 * heapq.heappop(maxHeap) #reverted back to postive
                run -= 1                          #decrement
                if run > 0:
                    q.append((run, time + n))

            if q and q[0][1] <= time:
                cnt, t = q.popleft()
                cnt *= -1
                heapq.heappush(maxHeap,cnt)

        return time
        
        #time | heap before | run | queue after | moved back to heap
        #1       (3,3)         2    (2,3)               3 <= time nope
        #2       [3]           2    (2,4)(2,3)          3 <= time nope
        #3       []            -    (2,4)               3 <= time yes 2
        #4       [2]           1
        #5
        #6
        #7
        #8

            

        #use a max heap to pick the task with the most copies left


        #trying to trace with claudes given input
        #time | heap before | run | queue after | moved back to heap
        #                            
        #1          [3,3]     3->2   (2,3)             ----  
        #2          [3]       3->2   (2,3) (2,4)     at time 3?
        #3          []        idle   (2,3) (2,4)      2
        #4          [2]       2->1   (1,6)            2
        #5          [2]       2->1   (1,7)(1,6)       -------
        #6          []        idle   (1,7)(1,6)       1
        #7          [1]       1->0   (1,7)            1 
        #8          [1]       1->0   -------          return 8
