# 881. Boats to Save People (Medium)
# https://leetcode.com/problems/boats-to-save-people/

class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        #[3, 2, 2, 1]  #weight limit = 4
        #if we have 1 person there will be 1 boat

        #sorting we always put the heaviest person with the lighest person -> two pointers on each end of the array
        #sorting the list would take n logn,

        #sort the list and have 2 pointers solution im going to go with
        
       
        #[1, 3, 3 ,3] liimit =4
        #       

        #sorting nlogn
        people = sorted(people) 
        l = 0
        r = len(people) - 1
        numBoats = 0
        if len(people) == 1:
            return 1

        while l <= r:
            if people[l] + people[r] <= limit:
                l += 1
                
            r -= 1
            numBoats += 1

        return numBoats
