# 1200. Minimum Absolute Difference (Easy)
# https://leetcode.com/problems/minimum-absolute-difference/

class Solution:
    def minimumAbsDifference(self, arr: list[int]) -> list[list[int]]:
        # 0  1   2   3    4   5   6   7
        #[3, 8, -10, 23, 19, -4, -14, 27]

        #Brute force we could do two for loops and get the distance between every number return min abs distance 4 in this case
        
        #We can get the pairs with calculated min abs distance by looping through again check pairs for distance of 4 ---- > O(n^2) + O(n^2) = O(n^2)




        #Potentially a sliding window solution
        #[3, 8, -10, 23, 19, -4, -14, 27]
        #                           l  r
          #5  18  #33   #4 #23  #19  #41



        #do the sorting solution

        #Sorting solution, sort the list go through the list once comparing neighbors nlogn
        #[-14, -10, -4, 3, 8, 19, 23, 27]
        # 

        l = 0
        r = 1
        result = []
        minAbsDist = float('inf')
        arr.sort()

        for i in range(1, len(arr)):
            minAbsDist = min(minAbsDist, abs(arr[i] - arr[i - 1]))

        ## find pairs with distance of minAbsDist

        ## now we can do a sliding window type solution

        while r < len(arr):
            if abs(arr[l] - arr[r]) == minAbsDist:
                result.append([arr[l], arr[r]])
            
            l += 1
            r += 1
            
        return result
