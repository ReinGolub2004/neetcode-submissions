# 904. Fruit Into Baskets (Medium)
# https://leetcode.com/problems/fruit-into-baskets/

class Solution:
    def totalFruit(self, fruits: list[int]) -> int:

        l = 0
        maxSub = 0
        currSub = 0
        uniqueFruits = 0

        #hashmap where k is the integer and v is the count of said integer
        count = defaultdict(int)
        
        
        #iterate through fruits with the right pointer
        for r in range(len(fruits)):
            #adding to the fruit counter
            
            if count[fruits[r]] == 0:
                uniqueFruits += 1
            
            count[fruits[r]] += 1
            currSub += 1

            

            #fix the current window, moving left pointer up until theres 2 fruits in the window
            while uniqueFruits > 2:
                count[fruits[l]] -= 1
                currSub -= 1
                if count[fruits[l]] == 0:
                    uniqueFruits -= 1
                
                l += 1

            maxSub = max(currSub, maxSub)
        return maxSub
