# 1004. Max Consecutive Ones III (Medium)
# https://leetcode.com/problems/max-consecutive-ones-iii/

class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        
        
        #brute force would be to starting from every indice see how far we can get with k flips
        #say we start at index 0 which is a 1 we keep going left until we flip k amount of 0's
        #we would keep track of a variable for how far we got 
        #this wastes time because for instance at index 1 we already know theres going to be a better window

        #two pointers / sliding window -> go through the list once -> O(n)


        #tracing this solution
        #1 1 1 0 0 0 1 1 1 1 0,   k = 2
        #          r       
        #k = 2, max = 5
        #move the l pointer up until k <= 2

        l = 0
        count = 0
        longest = 0
        for r in range(len(nums)):

            if nums[r] == 0:
                count += 1 #count will be 3

            while count > k:

                if nums[l] == 0:
                    count -= 1
                l += 1

            longest = max(longest, r - l + 1)

        return longest

        #1 1 1 0 0 0 1 1 1 1 0
        #        l         r
        #count = 2
        #longest = 6
