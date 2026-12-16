# 238. Product of Array Except Self (Medium)
# https://leetcode.com/problems/product-of-array-except-self/

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        #[1,2,3,4]
        #[24, 12, 8 , 6]

        #brute force
        #for every integer go through the array and multiply by every integer that isnt that index
        #for i in range(len(nums))
            #for j in range(len(nums))
            #if j != i
            #product *= nums[j]
        #rough code n^2
       
        #[0, 1, 2, 3]
        #[1, 2, 3, 4]

        #[1, 2, 6, 24]
        #[24,24,12,4]

        #[24,12,8, 6]
        #make a forward product and reverse product add the two at whatever indice we need the answer for
        result = []
        forward = []
        product = 1
        #build forward product
        for num in nums:
            product *= num
            forward.append(product)

        #build reverse product
        reverse = []
        product = 1
        for i in range(len(nums) - 1, -1, -1):
            product *= nums[i]
            reverse.append(product)
        reverse.reverse()
        
        #trace example one 
        #1, 2, 3, 4

        #1, 2, 6, 24 forward

        #24,24,12, 4 reverse

        #24,12,8,6 expected answer
        for i in range(len(nums)):
            if i == 0:
                result.append(reverse[1])
            elif i == len(nums) - 1:
                result.append(forward[i-1])
            else:
                result.append(forward[i-1] * reverse[i+1])
        return result
