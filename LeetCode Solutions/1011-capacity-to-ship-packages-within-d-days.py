# 1011. Capacity To Ship Packages Within D Days (Medium)
# https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/

class Solution:
    def days_needed(self, capacity: int, weights: list[int]) -> int:
        days = 0                    #1, 2, 3, 4, 4 cap = 5 
        daySum = 0                     
        for weight in weights:
            if weight + daySum > capacity:
                days += 1
                daySum = 0
            daySum = weight + daySum
        if daySum != 0:
            days += 1
        return days
                
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        capacities = range(max(weights), sum(weights))
        l = max(weights)
        r = sum(weights)
        while l <= r:
            m = (l+r) // 2
            
            if self.days_needed(m, weights) > days:
                l = m + 1

            elif self.days_needed(m, weights) <= days:
                r = m - 1

        return l
