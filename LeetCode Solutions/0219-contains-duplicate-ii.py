# 219. Contains Duplicate II (Easy)
# https://leetcode.com/problems/contains-duplicate-ii/

class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:

        #Example 1
        
        #[1, 2, 3, 1],  k = 3, k is the max distance between two equal integers
        # i        j and abs 0 - abs 3 <= 3

        #brute force
        #iterate with two for loops marking distance of equal pairs O(n^2)

        #dictionary with key value pairs where key is the number and value is index
      #num  #ind
        #1 : 0
        #2 : 1
        #3 : 2
        #1 : 3 
        
        #if key is seen we return the distance of the current index minus where it was seen
        #seenMap = defaultdict(int)

        #for index, value in enumerate(nums):
            #0 , 1
            #1 , 2
            #2 , 3
            #3 , 1

            #if value in seenMap:
               #istance = index - seenMap[value]
               #if distance <= k:
                #return True
            
            #seenMap[value] = index

        #return False



        #sliding window approach
        #we can have a window that is k long and compare the l and r
        # 0  1  2  3  4  5

        #[0, 1, 2, 3, 5, 1]
        #    l   ..k  r 
        #if the num[l] == num[r] return True


        #l = 0
        #r = k

        #while r < len(nums):
            #if nums[l] == nums[r]:
                #return True

            #l += 1
            #r += 1



        window = set()

        for i, num in enumerate(nums):

            if num in window:
                return True

            window.add(num)

            if len(window) > k:
                window.remove(nums[i - k])


        return False



        return False
