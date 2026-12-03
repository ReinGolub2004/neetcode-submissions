# 215. Kth Largest Element in an Array (Medium)
# https://leetcode.com/problems/kth-largest-element-in-an-array/

class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        #[3,2,1,5,6,4]
        #brute force
        #sort and then return the k to last element

        #O(nlogn) where nlogn is how long it takes to sort the array

        #O(n) using a heap we do one pass keeping a minheap "cull out the smaller values"
        #3,2,1,5,6,4
        
        #heap =  [5,6]

        #remember to keep heap at length k
        
        heap = []

        for num in nums:
            if len(heap) < k:
                heapq.heappush(heap, num)

            elif len(heap) == k:
                if heap[0] < num:
                    heapq.heappop(heap)
                    heapq.heappush(heap,num)

        return heap[0]

        #-1, 2, 0
        #-1,2
