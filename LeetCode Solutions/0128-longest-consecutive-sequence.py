# 128. Longest Consecutive Sequence (Medium)
# https://leetcode.com/problems/longest-consecutive-sequence/

class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        #first note duplicates dont count so we can make the input into a set to get rid of duplicates
        #find the first of a sequence by checking if that number - 1 is in the set
        #keep a max for the count of each sequence that we check, and we only have to check things that are the start of a sequence

        #example 1
        #[100, 4, 200, 1, 3, 2]
        #convert into a set
        #for num in set
        #if num - 1 not in set:
        #start our count checking for num + 1 incrementing if its found
        #increment our max sequence and compare it to the current max
        #potentially add these numbers in a sequence to a seen set? i think that num - 1 handles this check anyways

        #we check the list at most one time because of the logic of num - 1 becoming O(n) time complexity
        #get go ahead to code
        if not nums:
            return 0

        maxSequence = 1
        numSet = set(nums)
        
        for num in numSet:
            if num - 1 not in numSet:
                currSequence = 1
                while num + 1 in numSet:
                    currSequence += 1
                    maxSequence = max(currSequence, maxSequence)
                    num += 1
        return maxSequence
