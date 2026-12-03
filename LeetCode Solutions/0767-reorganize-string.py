# 767. Reorganize String (Medium)
# https://leetcode.com/problems/reorganize-string/

class Solution:
    def reorganizeString(self, s: str) -> str:
        #get a count of every character
        #s = "aab" a:2 , b : 1
        #prioritize the most frequent count of a character with a maxheap and build a string
        #its only lowercase english letters -> at most were going to have 26 counts

        #a,a,a,b,b,b,c,d,e,a,d
        #counts a : 4, b : 3, c : 1, d: 2, e : 1       
        #maxheap [(2,b), (2,d), (1,e)]
        #queue    
        #(2,a)
        #take the biggest element of the heep append it to result
        #a,b,a

        #we know we cant build how are we going to know to return ""
        #a, a, a, c
        #maxheap = 
        #(1,a)
        #a,c,a
        #if there isnt anything in the heap we return ""

        #a, a, b 
        #a : -2, b : -1
        counts = defaultdict(int)
        h = []
        q = deque()
        result = []
        for l in s:
            counts[l] -= 1
        
        for l, c in counts.items():
            h.append((c, l))

        heapq.heapify(h)

        #heap  
        #queue (-1, a)
        #result = aba
        
        while h or q:

            if q and not h:
                return ""

            c, l = heapq.heappop(h)
            c *= -1
            c -= 1
            result.append(l)

            if q:
                c2, l2 = q.popleft()
                heapq.heappush(h, (c2,l2))

            if c != 0:
                q.append((-1*c,l))

        return "".join(result)
