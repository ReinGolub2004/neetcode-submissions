# 735. Asteroid Collision (Medium)
# https://leetcode.com/problems/asteroid-collision/

class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        #result [] for end answer

        result = []
        #stack [] storing positive asteroids

        stack = []
        #for loop that goes from left to right until it gets through the asteroids

        #asteroids traveling right
        for a in asteroids:
            if a > 0:
                stack.append(a)
        #asteroids traveling left
            if a < 0:
                if not stack:
                    result.append(a)
        #while loop that pops the top of the positives until the negatives win or are gone
                while stack and abs(a) >= stack[-1]:
                    if stack[-1] == abs(a):
                        stack.pop()
                        break
                    
                    stack.pop()
                    if not stack:
                        result.append(a)

        if stack:
            for a in range(len(stack)):
                result.append(stack[a])
                
        return result





                
                
    

            

        #if they are equal than we pop the stack and go increment for loop
