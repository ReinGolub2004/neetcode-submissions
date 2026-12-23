# 787. Cheapest Flights Within K Stops (Medium)
# https://leetcode.com/problems/cheapest-flights-within-k-stops/

class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        #directed graph weighted edges
        #build an adj list

        #ex 1 adj list we store dest cost tuples
        #0 : (1,100)
        #1 : (2,100) (3,600)
        #2 : (0,100) (3,300)

        

        #source 1 dest 3  2 stops
        #initialize minheap
        if src == dst:
            return 0

        heap = []
        adj = defaultdict(list)

        for frm, to, price in flights:
            adj[frm].append((to,price))

        if src not in adj:
            return -1

        heapq.heappush(heap, (0, src, -1))
        
        
        fewest = {}

        while heap:
            price, curr, stops = heapq.heappop(heap)

            if curr == dst:
                return price

            if stops == k or (curr in fewest and stops >= fewest[curr]):
                continue
            fewest[curr] = stops

            for newCurr, newPrice in adj[curr]:
                heapq.heappush(heap, (newPrice + price, newCurr, stops + 1))

        return -1
