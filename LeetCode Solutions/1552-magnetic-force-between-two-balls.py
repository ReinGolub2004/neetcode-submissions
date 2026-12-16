# 1552. Magnetic Force Between Two Balls (Medium)
# https://leetcode.com/problems/magnetic-force-between-two-balls/

class Solution:
    def maxDistance(self, position: list[int], m: int) -> int:
       
        #1 2      7 8 9     #2 balls
        
        #distance = |x - y|
        #force is the difference between two indices
        #find the minimum gap between indices
        #keep trying distances until we have a valid distance
        #furthest right valid distance


        #what defines a valid distance -> we can put balls in baskets such that they are that far apart
        position.sort()
        #1, 2, 3, 4, 7
        def validConfiguration(distance):
            minimum = position[0]
            validBalls = 1
            for i in range(1, len(position)):
                if position[i] - minimum >= distance:
                    validBalls += 1
                    minimum = position[i]
                if validBalls == m:
                    return True
            return False


        #largest distance thats true
        l = 0
        r = max(position) - min(position)
        while l < r:
            mid = (l + r + 1) // 2

            if not validConfiguration(mid):
                r = mid - 1
                
            else:    
                l = mid

        return l
