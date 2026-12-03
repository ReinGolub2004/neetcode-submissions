# 907. Sum of Subarray Minimums (Medium)
# https://leetcode.com/problems/sum-of-subarray-minimums/

class Solution:
    def sumSubarrayMins(self, arr: list[int]) -> int:
        #3, 1, 2, 4
        #adding up the minimum of every possible subarray
        #make a tree of all the subarrays and dfs it
        
        #use a stack and alwaysn keep the minimum at the top
        #i #v  #subarrays where 
               #its the min
        #0  3      1             
        #1  1      6
        #2  2      2
        #3  4      1

        MOD = 10**9 + 7
        minsum = 0
        stack = []
        
        for index, num in enumerate(arr):
            while stack and stack[-1][1] > num:
                i, n = stack.pop()
                left = i - stack[-1][0] if stack else i + 1
                right = index - i
                minsum += n * left * right

            stack.append((index,num))

            #sum = 3
            #(1,1)(2,2)(3,4)
        while stack:
            i, n = stack.pop()
            left = i - stack[-1][0] if stack else i + 1
            right = len(arr) - i
            minsum += n*left*right
        return minsum % MOD
