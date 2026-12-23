# 416. Partition Equal Subset Sum (Medium)
# https://leetcode.com/problems/partition-equal-subset-sum/

class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        #input: arr of nums
        #output: boolean true if it can be partitioned false otherwise

        #[1,5,11,5]
        #binary search answers sums? too hard to check
        #dfs pass down sum compare with leftover could work would need to build every subset

        #2 equal subset sums -> 1/2 of total sum
        #dp solution
        #any combination of nums that equals target / 2 we return true
        

        total = sum(nums)
        if total % 2 != 0:
            return False
        
        target = total // 2
        #target = 7

        # 0 1 2 3 
        #[2,3,4,5]

      #   0 1 2 3 4 5 6 7
      #dp[T F F F F F F F]

      #[1,2,5]
      #target = 4
      #[2,2,3,5]
      # 0 1 2 3 4 5 6
      #[T F F F F F F]

        dp = [False] * (target + 1)
        dp[0] = True
        for num in nums:
            if num > target:
                return False
            
            for i in range(target, -1, -1):
                if (i - num) >= 0 and dp[i - num] == True:
                    dp[i] = True
                
                if dp[target] == True:
                    return True


        return False
