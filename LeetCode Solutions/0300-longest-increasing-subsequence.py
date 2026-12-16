# 300. Longest Increasing Subsequence (Medium)
# https://leetcode.com/problems/longest-increasing-subsequence/

class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        #longest increasing subsequence is saying indice matters 
        #brute force checking from every indice would break if we keep a running max because you can skip nums
        #this leads to a dynamic programming approach where we build it from each indice

        #start from front and build dp[len(nums)]

        #[10,9, 2, 5 ,3 ,7 ,101  ,18]
        
    #dp  [1, 1, 1, 2, 2, 3  4    4     ]
    

    #look at value of i-1
    #if i-1 < add one
    #if i-1 > stay the same

       #[0,1,0,3,2,3]
    #dp [1,2,2,3,3,4]
    
                                #max 1000
        # 0  1  2  3  4  5  6  7    8    9 10 11 12 13 14  15  16  17
        #[1, 7, 2, 3, 4, 8, 9, 10, 1000, 2, 3, 1, 3, 0 ,1, 11, 12, 13]
    #dp  [1  2  2  1  1  1  1   1   1    1  1  1  1  1  1  1    1   1]
    #           
        n = len(nums)
        dp = [1] * n
        ans = 1
        for i in range(1, n):
            cur = nums[i]
            maximum = 1
            for j in range(i - 1, -1, -1):
                if nums[j] < cur:
                    maximum = max(dp[j] + 1, maximum)
                elif nums[j] == cur:
                    maximum = max(dp[j], maximum)
            dp[i] = maximum
            ans = max(ans, maximum)
        return ans
