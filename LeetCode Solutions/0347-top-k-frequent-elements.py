# 347. Top K Frequent Elements (Medium)
# https://leetcode.com/problems/top-k-frequent-elements/

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        #Traces 

        #[1 1 1 2 2 3] k = 2 
        # 1:3  2:2 3:1
        #return 2 highest counts

        #[4, -1, 4, -1 , 4, 7] k = 1
        # -1:2  4:3   7:1
        #return highest count

        #brute force
        #go through the list coutning every elements O(n)
        #sort all of the counts logn -> return the k most frequent (nlogn)

        #CODE
        counts = defaultdict(int)
        h = []
        result = []


        for num in nums:
            counts[num] += 1

        for num, count in counts.items():                   
            heapq.heappush(h, (count, num))
            if len(h) > k:
                heapq.heappop(h)

        for count, num in h:
            result.append(num)

        return result
       
       #trace before submission
       #nums[4, -1, 4, -1, 4, 7], k = 1
       #counts[4:3, -1:2 7:1]
       #h [3:4 )]
