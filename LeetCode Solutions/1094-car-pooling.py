# 1094. Car Pooling (Medium)
# https://leetcode.com/problems/car-pooling/

class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        #capacity empty seats
        #                 p f t     p f t
        #example trips = [2,1,5] , [3,3,7]
        #      0 1 2 3 4  5 6 7
        #info [0 2 0 3 -2 0 -3 ]

        #info = [0] * 1001

        #[start:stop:step]
        #for people, frm, to in trips:
            #info[frm] += people
            #info[to] -= people
        #peopleSum = 0
        #for i in range(len(info)):
            #peopleSum += info[i]
            #if peopleSum > capacity:
                #return False
        #return True

        #priority queue solution
        h = []
        remove = []

        for people, frm, to in trips:
            heapq.heappush(h, (frm, to, people))

        peopleSum = 0
        while h:
            frm, to, people = heapq.heappop(h)

            while remove and frm >= remove[0][0]:
                removeTo, removePeople = heapq.heappop(remove)
                peopleSum -= removePeople
            
            peopleSum += people
            if peopleSum > capacity:
                return False

            heapq.heappush(remove, (to, people))

        return True
