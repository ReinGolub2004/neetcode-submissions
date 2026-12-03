# 853. Car Fleet (Medium)
# https://leetcode.com/problems/car-fleet/

class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        #initialize a stack
        stack = []
        
        #sort and zip positions and speed into pairs in descending order call it pairs
        pairs = sorted(zip(position, speed), reverse=True)

        #go through each position speed pair
        for position, speed in pairs:
            #add first to stack
            if not stack:
                stack.append((position,speed))
             
        
        #if next arrival <= stack[-1] arrival we ignore it
            elif ((target - position) / speed) > ((target - stack[-1][0]) / stack[-1][1]):
                stack.append((position,speed))
        #where arrival = (target - position) / speed

        #if next arrival > stack[-1] we append it

        #and the end of this algo we return the len of the stack which is how many fleets there are 
        return len(stack)
