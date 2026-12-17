# 456. 132 Pattern (Medium)
# https://leetcode.com/problems/132-pattern/

class Solution:
    def find132pattern(self, nums: list[int]) -> bool:
        #brute force
        #two for loops checking checking each start trying that as the min
        #i is start we try
        #j changes max until we get an update
        #1, 2, 3, 4, 5 ,6
        #i              j

        #o(n^2)

        #6 3 5 1 2 1 4
        #for every max - min we have a range and we need a value that fits in that range

        #6
        #[6,6], [3,5] [1,4]


        stack = []

        #[min, max]

        for n in nums:

            #init, or n is a new smallest - > start new range
            if not stack or n < stack[-1][0]:
                stack.append([n,n])


            #if n is in the top of stacks range -> true
            elif n > stack[-1][0] and n < stack[-1][1]:
                    return True

            #if n is greater than the max we update max
            elif n > stack[-1][1]:
                stack[-1][1] = n
                top = stack.pop()

                while stack and stack[-1][1] <= n:
                    stack.pop()

                if stack and stack[-1][0] < n:
                    return True

                stack.append(top)

        return False
