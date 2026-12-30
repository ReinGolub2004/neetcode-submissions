# 334. Increasing Triplet Subsequence (Medium)
# https://leetcode.com/problems/increasing-triplet-subsequence/

class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        #input list of nums
        #need a triplet of indices that is increasing as a subsequence
        #output return true or false

        #[1, 5, 1, 2, 4]
        #seen set?

        #[1,2,4]

        #[5, 8, 6, 1, 5, 2, 3]
        #o(n^2)
        #[1, 2, 2, 1, 2, 2, 3]

        smallest = float('inf')
        stack = [(float('inf'), 0)]

        for i in range(len(nums)):

            if nums[i] < smallest:
                smallest = nums[i]

                if stack[-1][1] < 2:
                    stack.pop()
                    stack.append((smallest, 1))

            elif nums[i] > smallest and nums[i] < stack[-1][0]:
                curr, streak = stack.pop()
                stack.append((nums[i], 2))

            elif nums[i] > stack[-1][0]:
                curr, streak = stack.pop()

                if streak + 1 == 3:
                    return True

                stack.append((nums[i], streak + 1))

        return False

        # 0 1 2 3 4 5
        #[2,1,5,0,4,6]

       #()
       #smallest = 2 (2,1)
       #smallest = 1 (1,1)
       #smallest = 1 (5,2)
       #smallest = 0 (5,2)
       #smallest = 0 (4,2)
       #
