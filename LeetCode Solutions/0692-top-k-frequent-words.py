# 692. Top K Frequent Words (Medium)
# https://leetcode.com/problems/top-k-frequent-words/

class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:
        #count word counts using a hashmap
        #convert them into tuples
        #keep track of the k most frequent tuples sorted by frequency -> tiebreaker lexicographically
        #design a class that customizes our tuples such that when we compare words it pops the ones later in the alphabet first
        #example 
        #a, a, b, b, c, c, d, d, d with k = 3
        #string : count
        #a : 2
        #b : 2
        #c : 2
        #d : 3
        #build minheap thats technically a maxheap with negatives
        #convert count hashmap into tuples that we can push into the heap pop the heap when len(heap) > k
        #(2,c) (2,a) (3,d)

        class Pair:
            def __init__(self, count, string):
                self.count = count
                self.string = string
            def __lt__(self, other):
                #return true if self is weaker than the other, should be thrown away first
                #(2,c) < (2,a) example this should return true 
                if self.count != other.count:
                    return self.count < other.count
                return self.string > other.string
        #takes in (2,c) < (2,a)

        #initialize heap
        h = []
        result = []
        #make the count dict
        
        counts = defaultdict(int)
        for s in words:
            counts[s] += 1

        #make the pairs and add them to the heap
        for string, count in counts.items():
            heapq.heappush(h, Pair(count, string))
            if len(h) > k:
                heapq.heappop(h)

     #example run
     ##a, a, b, b, c, c, d, d, d with k = 3
        #string : count
        #a : 2
        #b : 2
        #c : 2
        #d : 3
        #pair objects (a,2) (b,2) (c,2) (d,3)
        #arbitrarillty push them in this order
        #heap to start
        #(a,2)
        #(b,2)(a,2)
        #(c,2)(b,2)(a,2)
        #(c,2)(b,2)(a,2)(d,3) pop c,2
        #(b,2)(a,2)(d,3) is our ending heap
        while h:
            string = heapq.heappop(h).string
            result.append(string)
        return result[::-1]
