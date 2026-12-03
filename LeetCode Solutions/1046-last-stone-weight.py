# 1046. Last Stone Weight (Easy)
# https://leetcode.com/problems/last-stone-weight/

class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        if len(stones) == 1:
            return stones[0]
        
        #2,7,4,1,8,1
        #build a maxheap  
        h = [-s for s in stones]
        heapq.heapify(h)



        while len(h) >= 2:
            y = -1 * heapq.heappop(h)
            x = -1 * heapq.heappop(h)

            y -= x
            if y > 0:
                heapq.heappush(h, -1*y)
        



        if len(h) == 0:
            return 0
        elif len(h) == 1:
            return -1 * h[0]


        
    
        
        #if y > 0:
        #heapq.heappush(y)
        #if len(q) == 0:
        #return 0
        #if len(q) < 2:
        #return q[0]
