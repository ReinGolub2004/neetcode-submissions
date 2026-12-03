# 973. K Closest Points to Origin (Medium)
# https://leetcode.com/problems/k-closest-points-to-origin/

class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        #[3,3] [5,-1], [-2,4], [-2,4], k=3 return [3,3] [-2,4], [-2,4]
        #18     26      20       20
        
        
        
        #calculate the distance
        #push distance, (point) into maxheap
        #pop the largest distance once once size of desired k
        #return the k points left


        result = []
        h = []

        #distance calculation
        for x, y in points:
            distance = ((x*x) + (y*y)) *-1
            heapq.heappush(h, (distance, [x, y]))
            if len(h) > k:
                heappop(h)
            #(20, (1, 1))

        for distance, point in h:
            result.append(point)
        
        return result

        #point | dist            | h after push (the actual list) | which tuple got removed | h after
        #[3,3]  -(3*3 +3*3) = -18    (-18 , [3,3])                      x                      x  
        #[5,-1] -(25 + 1) = -26      (-26,  [5, 1]), (-18, [3,3])       x                      x
        #[-2,4] -(4 + 16) = -20      (-26, [5,1]), (-20, [-2,4]),) (-16, [3,3])
        #[-2,4]
