# 846. Hand of Straights (Medium)
# https://leetcode.com/problems/hand-of-straights/

class Solution:
    def isNStraightHand(self, hand: list[int], groupSize: int) -> bool:
        #use a hashmap with counts of the hands
        #O(1) to check if next element is in the dict
        #decrement count when we add it to a group
        #find the start of runs looking for cards where there arent any before it perhaps
        
        if len(hand) % groupSize != 0:
            return False
        
        counts = defaultdict(int)
        for num in hand:
            counts[num] += 1
        
        for num in hand:
            start = num
            while counts[start - 1] > 0:
                start -= 1
            
            while start <= num:
                while counts[start] > 0:
                    for card in range(start, start + groupSize):
                        if counts[card] == 0:
                            return False
                        counts[card] -= 1
                start += 1
                
        return True
